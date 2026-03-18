import { createRouter, createWebHistory } from 'vue-router'
import { useUserStore } from '@/stores/user'

const router = createRouter({
  history: createWebHistory('/'),
  routes: [
    {
      path: '/',
      name: 'home',
      component: () => import('@/views/HomeView.vue')
    },
    {
      path: '/login',
      name: 'login',
      component: () => import('@/views/auth/LoginView.vue')
    },
    {
      path: '/register',
      name: 'register',
      component: () => import('@/views/auth/RegisterView.vue')
    },
    {
      path: '/platform',
      component: () => import('@/views/layout/MainLayout.vue'),
      meta: { requiresAuth: true },
      children: [
        {
          path: '',
          redirect: '/platform/collective'
        },
        {
          path: 'collective',
          name: 'collective',
          component: () => import('@/views/collective/CollectiveView.vue'),
          meta: { title: '集采集销' }
        },
        {
          path: 'collective/:id',
          name: 'collectiveDetail',
          component: () => import('@/views/collective/CollectiveDetailView.vue'),
          meta: { title: '采购详情' }
        },
        {
          path: 'sale/:id',
          name: 'saleDetail',
          component: () => import('@/views/collective/SaleDetailView.vue'),
          meta: { title: '销售详情' }
        },
        {
          path: 'trading',
          name: 'trading',
          component: () => import('@/views/trading/TradingView.vue'),
          meta: { title: '撮合交易' }
        },
        {
          path: 'trading/supply/:id',
          name: 'supplyDetail',
          component: () => import('@/views/trading/SupplyDetailView.vue'),
          meta: { title: '商品详情' }
        },
        {
          path: 'manufacturing',
          name: 'manufacturing',
          component: () => import('@/views/manufacturing/ManufacturingView.vue'),
          meta: { title: '共享制造' }
        },
        {
          path: 'manufacturing/:type/:id',
          name: 'manufacturingDetail',
          component: () => import('@/views/manufacturing/ManufacturingDetailView.vue'),
          meta: { title: '共享制造详情' }
        },
        {
          path: 'logistics',
          name: 'logistics',
          component: () => import('@/views/logistics/LogisticsView.vue'),
          meta: { title: '物流仓储' }
        },
        {
          path: 'logistics/:type/:id',
          name: 'logisticsDetail',
          component: () => import('@/views/logistics/LogisticsDetailView.vue'),
          meta: { title: '物流详情' }
        },
        {
          path: 'finance',
          name: 'finance',
          component: () => import('@/views/finance/FinanceView.vue'),
          meta: { title: '金融服务' }
        }
      ]
    },
    {
      path: '/admin/login',
      name: 'adminLogin',
      component: () => import('@/views/admin/LoginView.vue')
    },
    {
      path: '/admin/dashboard',
      name: 'adminDashboard',
      component: () => import('@/views/admin/DashboardView.vue'),
      meta: { requiresAdmin: true }
    },
    {
      path: '/admin/collective',
      name: 'adminCollective',
      component: () => import('@/views/admin/CollectiveManagementView.vue'),
      meta: { requiresAdmin: true }
    },
    {
      path: '/admin/trading',
      name: 'adminTrading',
      component: () => import('@/views/admin/TradingManagementView.vue'),
      meta: { requiresAdmin: true }
    },
    {
      path: '/admin/manufacturing',
      name: 'adminManufacturing',
      component: () => import('@/views/admin/ManufacturingManagementView.vue'),
      meta: { requiresAdmin: true }
    },
    {
      path: '/admin/logistics',
      name: 'adminLogistics',
      component: () => import('@/views/admin/LogisticsManagementView.vue'),
      meta: { requiresAdmin: true }
    },
    {
      path: '/admin/finance',
      name: 'adminFinance',
      component: () => import('@/views/admin/FinanceManagementView.vue'),
      meta: { requiresAdmin: true }
    }
  ]
})

// 路由守卫
router.beforeEach((to, _from, next) => {
  const userStore = useUserStore()
  
  if (to.meta.requiresAuth && !userStore.token) {
    next('/login')
  } else if (to.meta.requiresAdmin && !localStorage.getItem('adminToken')) {
    next('/admin/login')
  } else {
    next()
  }
})

export default router
