<template>
<div>
    <header>
        <MainMenu v-if="openMenu" @closeMenu="openMenu = false" />
        <div class="headerMenu" @click="openMenu = true">{{ selectLanguage == "zh" ? "菜单" : "Меню"}} <div class="arrow">▼</div></div>
    </header>

    <div class="container">
        
        <h1 class="name">{{ selectLanguage == "zh" ? "添加店铺" : "Добавить магазин"}}</h1>

        <input v-model="newShop.name" type="text" :placeholder="selectLanguage == 'zh' ? '店铺名称' : 'Название магазина'">
        <input v-model="newShop.client_id" type="text" placeholder="Client ID">
        <input v-model="newShop.api_key" type="text" :placeholder="selectLanguage == 'zh' ? 'API密钥' : 'Ключ API'">

        <div>
            <button class="backGray" @click="router.push({name: 'OzonStorage'})">{{ selectLanguage == "zh" ? "取消" : "Отмена"}}</button>
            <button @click="addNewShop">{{ selectLanguage == "zh" ? "添加" : "Добавить"}}</button>
        </div>

        <!-- <div class="message" v-if="showMessage">{{ selectLanguage == "zh" ? "店铺添加成功" : "Магазин успешно добавлен"}}</div> -->
    </div>

    <ChangeLanguage @changeLanguage="setLanguage" />
    <Notification :message="messageNotification" :status="statusNotification" />
</div>
</template>

<script>
import MainMenu from '../components/MainMenu.vue';
import ChangeLanguage from '../components/ChangeLanguage.vue'
import Notification from '../components/Notification.vue'

import {useRouter } from 'vue-router'
import {language} from "../getLanguage.js"

import {addShop} from "../api/addShop.js"

export default {
    components: {
        MainMenu,
        ChangeLanguage,
        Notification
    },
    data() {
        return {
            newShop: {
                "name": "",
                "client_id": "",
                "api_key": ""
            },
            showMessage: false,
            openMenu: false,
            messageNotification: '',
            statusNotification: null,

            selectLanguage: language(),
            router: useRouter(),
        }
    },

    methods: {
        clearNewShop() {
            this.newShop.name = "";
            this.newShop.client_id = "";
            this.newShop.api_key = "";
        },

        async addNewShop() {
            let data = await addShop(this.newShop);
            this.messageNotification = data.message;
            this.statusNotification = data.status
            if (!data.status) {return};

            this.clearNewShop();
        },

        setLanguage() {
            this.selectLanguage = language()
        }
    }
}
</script>

<style scoped>
header {
    width: 100vw;
    height: 10vh;
    background-color: #005bff;
    border-bottom: 3px solid #004ad3;

    display: flex;
    align-items: center;
}

.headerMenu {
    margin: 25px;
    color: white;
    font-size: 30px;
}

.arrow {
    display: inline;
    font-size: 20px;
}

.name {
    font-size: 30px;
}

.container {
    display: flex;
    flex-direction: column;
    justify-content: flex-start;
    align-items: center;
}

input {
    margin: 8px;
    padding: 5px;
    width: 30vh;
    font-size: 15px;
}

button {
    width: 96.7px;
    margin: 10px 20px;
    padding: 5px 10px;
    font-size: 17px;
    background-color: rgb(126, 136, 255);
    /* color: white; */
}
.message {
    margin: 10px;
    font-weight: 600;
    font-size: 20px;
    color: green;
}

.backGray {
    background-color: rgb(170, 170, 170);
}
</style>