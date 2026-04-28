<template>
<div>
    <header>
        <MainMenu v-if="openMenu" @closeMenu="openMenu = false" />
        <div class="headerMenu" @click="openMenu = true">{{ selectLanguage == "zh" ? "菜单" : "Меню"}} <div class="arrow"> ▼</div></div>
    </header>

    <div class="container">
        
        <h1 class="name">{{ selectLanguage == "zh" ? "	录入商品至实体库存" : "Добавить товар на физический склад"}}</h1>

        <input v-model="nameItem" type="text" :placeholder="selectLanguage == 'zh' ? '商品名称' : 'Название товара'">
        <input v-model="countItem" type="text" :placeholder="selectLanguage == 'zh' ? '数量' : 'Количество'">
        <input v-model="minCountItem" type="text" :placeholder="selectLanguage == 'zh' ? '	最低阈值（最低安全库存)' : 'Минимальный порог'">
        <input type="file" accept="image/*" ref="inputImage">
        <div>
            <button class="backGray" @click="router.push({name: 'PhysStorage'})">{{ selectLanguage == "zh" ? "	取消" : "Отмена"}}</button>
            <button @click="addProduct">{{ selectLanguage == "zh" ? "	增加" : "Добавить"}}</button>
        </div>

        <!-- <div class="message" v-if="showMessage">{{ selectLanguage == "zh" ? "	商品录入成功" : "Товар успешно добавлен"}}</div> -->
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

import {addItem} from "../api/addItem.js"

export default {
    components: {
        MainMenu,
        ChangeLanguage,
        Notification
    },
    data() {
        return {
            nameItem: "",
            countItem: "",
            minCountItem: "",
            showMessage: false,
            openMenu: false,
            messageNotification: '',
            statusNotification: null,

            selectLanguage: language(),
            router: useRouter(),
        }
    },

    methods: {
        clearInput() {
            this.nameItem = "";
            this.countItem = "";
            this.minCountItem = "";
            this.$refs.inputImage.value="";
        },

        async addProduct() {
            let imageItem = this.$refs.inputImage.files[0];
            let formData = new FormData();
            formData.append("image", imageItem);

            let data = await addItem(this.nameItem, this.countItem, this.minCountItem, formData);
            this.messageNotification = data.message;
            this.statusNotification = data.status
            if (!data.status) {return};
        
            this.clearInput();

            
                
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