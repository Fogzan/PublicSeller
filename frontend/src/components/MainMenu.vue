<template>
    <div class="menu" @wheel.prevent @scroll.prevent>
        <div class="category" @click="router.push({name : 'FBSView'})">{{ selectLanguage == "zh" ? "首页" : "FBS"}}</div>
        <div class="category" @click="router.push({name : 'OzonStorage'})">{{ selectLanguage == "zh" ? "Ozon仓库" : "Склад OZON"}}</div>
        <div class="category" @click="router.push({name : 'PhysStorage'})">{{ selectLanguage == "zh" ? "实体仓库" : "Физический склад"}}</div>
        <div class="category" @click="router.push({name : 'SuppliesView'})">{{ selectLanguage == "zh" ? "实体仓库" : "Поставки"}}</div>
    </div>

    <div class="opacity" @click="$emit('closeMenu')" @wheel.prevent @scroll.prevent></div>
</template>

<script>
// @wheel.prevent @scroll.prevent
import {useRouter} from 'vue-router'
import {language} from "../getLanguage.js"

export default {
    created() {
        window.addEventListener("keydown", this.escClose);
    },

    unmounted() {
        window.removeEventListener("keydown", this.escClose);
    },

    data() {
        return {
            selectLanguage: language(),
            router: useRouter()
        }
    },

    emits: {
        closeMenu: null
    },

    methods: {
        escClose(event) {
            if (event.key == "Escape") {
                this.$emit('closeMenu');
            }
        },

    }
}

</script>

<style scoped>
template {
    width: 100%;
    height: 100%;
}
.menu {
    position: fixed;
    top: 0;
    left: 0;
    width: 20vw;
    height: 100vh;
    z-index: 2;
    background-color: white;
}

.opacity {
    z-index: 1;
	min-width: 100vw;
    width: 100%;
	min-height: 100vh;
    height: 100%;
	position: fixed;
	top: 0;
	left: 0;
	right: 0;
	bottom: 0;
	background: #000;
	opacity: 0.6;
}

.category {
    margin: 5px;
    padding: 15px;
    font-size: 25px;
    font-weight: 600;
}
.category:hover {
    background-color: orange;
}
</style>