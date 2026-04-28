import { createApp } from 'vue'
import App from './App.vue'

import { createRouter, createWebHistory } from 'vue-router'

import FBSView from "./views/FBSView.vue"
import PhysStorage from "./views/PhysStorage.vue"
import OzonStorage from "./views/OzonStorage.vue"
import AddShop from "./views/AddShop.vue"
import AddProduct from "./views/AddProduct.vue"
import SuppliesView from "./views/SuppliesView.vue"
import AddBlank from "./views/AddBlank.vue"


const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
      {
        path: "/",
        component: FBSView,
        name: 'FBSView'
    },

    {
      path: "/PhysStorage",
      component: PhysStorage,
      name: 'PhysStorage'
    },

    {
      path: "/OzonStorage",
      component: OzonStorage,
      name: 'OzonStorage'
    },

    {
      path: "/AddShop",
      component: AddShop,
      name: 'AddShop'
    },

    {
      path: "/AddProduct",
      component: AddProduct,
      name: 'AddProduct'
    },

    {
      path: "/SuppliesView",
      component: SuppliesView,
      name: 'SuppliesView'
    },
    {
      path: "/AddBlank",
      component: AddBlank,
      name: 'AddBlank'
    }
  ],
})

const app = createApp(App)

app.use(router)

app.mount('#app')
