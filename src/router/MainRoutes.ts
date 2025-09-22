const MainRoutes = {
  path: '/main',
  meta: {
    requiresAuth: true
  },
  redirect: '/main',
  component: () => import('@/layouts/dashboard/DashboardLayout.vue'),
  children: [
    {
      name: 'LandingPage',
      path: '/',
      component: () => import('@/views/dashboard/DefaultDashboard.vue')
    },
    {
      name: 'Dashboard',
      path: '/dashboard',
      component: () => import('@/views/dashboard/DefaultDashboard.vue')
    },
    {
      name: 'Typography',
      path: '/typography',
      component: () => import('@/views/typography/TypographyPage.vue')
    },
    {
      name: 'Colors',
      path: '/colors',
      component: () => import('@/views/colors/ColorPage.vue')
    },
    {
      name: 'Shadow',
      path: '/shadow',
      component: () => import('@/views/shadows/ShadowPage.vue')
    },
    {
      name: 'Color',
      path: '/icon/ant',
      component: () => import('@/views/icons/AntDesignIcons.vue')
    },
    {
      name: 'other',
      path: '/sample-page',
      component: () => import('@/views/StarterPage.vue')
    },
    {
      name: 'Experiments',
      path: '/experiments',
      component: () => import('@/views/ExperimentsPage.vue')
    },
    {
      name: 'Results',
      path: '/results',
      component: () => import('@/views/ResultsPage.vue')
    },
    {
      name: 'Documentation',
      path: '/documentation',
      component: () => import('@/views/DocumentationPage.vue')
    },
    {
      name: 'Code',
      path: '/code',
      component: () => import('@/views/CodePage.vue')
    },
    {
      name: 'RealEstate',
      path: '/real-estate',
      component: () => import('@/views/RealEstatePage.vue')
    },
    {
      name: 'NeuromorphicVisualization',
      path: '/neuromorphic-viz',
      component: () => import('@/views/NeuromorphicVisualizationPage.vue')
    },
    {
      name: 'UserGuide',
      path: '/user-guide',
      component: () => import('@/views/UserGuidePage.vue')
    }
  ]
};

export default MainRoutes;
