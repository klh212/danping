import { createRouter, createWebHistory } from 'vue-router'

const routes = [
  {
    path: '/',
    redirect: '/browse',
    name: 'Home',
    component: () => import('@/views/Home.vue'),
    children: [
      {
        path: 'browse',
        name: 'Browse',
        component: () => import('@/views/Browse.vue'),
      },
      {
        path: 'profile',
        name: 'Profile',
        component: () => import('@/views/Profile.vue'),
      },
      {
        path: 'service',
        name: 'Service',
        component: () => import('@/views/Service.vue'),
      },
    ],
  },
  {
    path: '/browse/detail/:id',
    name: 'Detail',
    component: () => import('@/views/Detail.vue'),
  },
  {
    path: '/register',
    name: 'Register',
    component: () => import('@/views/Register.vue'),
  },
  {
    path: '/login',
    name: 'Login',
    component: () => import('@/views/Login.vue'),
  },
  {
    path: '/settings',
    name: 'Settings',
    component: () => import('@/views/Settings.vue'),
  },
  {
    path: '/favorites',
    name: 'Favorites',
    component: () => import('@/views/Favorites.vue'),
  },
  {
    path: '/view-history',
    name: 'ViewHistory',
    component: () => import('@/views/ViewHistory.vue'),
  },
]

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes,
})

export default router
