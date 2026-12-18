from django.contrib.auth.models import User
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from .models import Post


class PostAPITests(APITestCase):
    def setUp(self):
        self.user1 = User.objects.create_user(username='alice', password='pass12345')
        self.user2 = User.objects.create_user(username='bob', password='pass12345')

        self.post1 = Post.objects.create(
            title='Alice first post', content='Hello world', author=self.user1
        )
        self.post2 = Post.objects.create(
            title='Bob first post', content='Hi there', author=self.user2
        )

        self.list_url = reverse('post-list')

    def test_unauthenticated_user_cannot_access_posts(self):
        response = self.client.get(self.list_url)
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_authenticated_user_sees_only_own_posts(self):
        self.client.force_authenticate(user=self.user1)
        response = self.client.get(self.list_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        titles = [p['title'] for p in response.data['results']]
        self.assertIn('Alice first post', titles)
        self.assertNotIn('Bob first post', titles)

    def test_create_post_sets_author_from_request_user(self):
        self.client.force_authenticate(user=self.user1)
        response = self.client.post(
            self.list_url, {'title': 'New post', 'content': 'Some content'}
        )
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['author'], 'alice')

    def test_user_cannot_retrieve_others_post(self):
        self.client.force_authenticate(user=self.user1)
        url = reverse('post-detail', args=[self.post2.id])
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_user_cannot_update_others_post(self):
        self.client.force_authenticate(user=self.user1)
        url = reverse('post-detail', args=[self.post2.id])
        response = self.client.patch(url, {'title': 'Hacked'})
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_user_can_update_own_post(self):
        self.client.force_authenticate(user=self.user1)
        url = reverse('post-detail', args=[self.post1.id])
        response = self.client.patch(url, {'title': 'Updated title'})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['title'], 'Updated title')

    def test_user_can_delete_own_post(self):
        self.client.force_authenticate(user=self.user1)
        url = reverse('post-detail', args=[self.post1.id])
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(Post.objects.filter(id=self.post1.id).exists())

    def test_search_by_title(self):
        self.client.force_authenticate(user=self.user1)
        Post.objects.create(title='Django tips', content='REST framework', author=self.user1)
        response = self.client.get(self.list_url, {'search': 'Django'})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        titles = [p['title'] for p in response.data['results']]
        self.assertIn('Django tips', titles)
        self.assertNotIn('Alice first post', titles)

    def test_pagination_is_five_per_page(self):
        self.client.force_authenticate(user=self.user1)
        for i in range(10):
            Post.objects.create(title=f'Post {i}', content='content', author=self.user1)
        response = self.client.get(self.list_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 5)
        self.assertIsNotNone(response.data['next'])

    def test_ordering_by_id_descending(self):
        self.client.force_authenticate(user=self.user1)
        response = self.client.get(self.list_url, {'ordering': '-id'})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        ids = [p['id'] for p in response.data['results']]
        self.assertEqual(ids, sorted(ids, reverse=True))
