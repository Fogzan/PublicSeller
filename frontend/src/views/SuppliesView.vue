<template>
<div>
    <header>
        <MainMenu v-if="openMenu" @closeMenu="openMenu = false" />
        <div class="headerMenu" @click="openMenu = true">{{ selectLanguage == "zh" ? "交货" : "Поставки"}}<div class="arrow"> ▼</div></div>

        <select v-model="selectSupplyName">
            <option disabled value="">{{ selectLanguage == "zh" ? "选择交付" : "Выбрать поставку"}}</option>
            <option class="supply" v-for="(supply, index) of allSupplies" :key="index">{{supply.name}}</option>
        </select>
        

        <button @click="showAddSupplieModal = true">{{ selectLanguage == "zh" ? "添加交付" : "Добавить поставку"}}</button>
        <button @click="router.push({name: 'AddBlank'})">{{ selectLanguage == "zh" ? "将项目添加到交付" : "Добавить товар в поставку"}}</button>
        <a class="download" @click.prevent="downloadHistoryOfSupplies">{{ selectLanguage == "zh" ? "下载交付历史记录" : "Скачать историю"}}</a>
    </header>

    <div class="containerColumn">

        <div class="containerRow nameCategory">
            <div class="null"></div>
            <div class="name nameName">{{ selectLanguage == "zh" ? "名称" : "Название"}}</div>
            <div class="name">{{ selectLanguage == "zh" ? "库存" : "Количество"}}</div>
            <div class="name">{{ selectLanguage == "zh" ? "坯料" : "Заготовки"}}</div>
            <div class="name">{{ selectLanguage == "zh" ? "	编辑" : "Действия"}}</div>
        </div>


        <div class="containerRow" v-for="(item, shop) of itemsSupply" :key="shop" :class="{ready: item.ready_quantity == item.required_quantity}"> 

            <img :src="apiUrl + '/static/' + item.image_path" alt="Картинка товара">
            <div class="text textName">{{ item.name }}</div>
            <div class="text">{{ item.required_quantity }}</div>

            <div class="text">
                <div class="textCount">{{ item.ready_quantity }}</div>
                <input class="counter" type="text" v-model="idChangeBlank[item._id]" :placeholder="selectLanguage == 'zh' ? '坯料' : 'Заготовки'"> 
                <div class="containerCounter">
                    <button class="add" @click="addBlank(item._id)">{{ selectLanguage == "zh" ? "增加" : "Добавить"}}</button>
                    <button class="minus" @click="minusBlank(item._id)">{{ selectLanguage == "zh" ? "重置" : "Отнять"}}</button>
                </div>
            </div>
 
            <div class="text wrapper">
                <button class="change" @click="openChangeBlankModal(item._id)">{{ selectLanguage == "zh" ? "编辑" : "Изменить"}}</button>
                <svg @click="deleteItem(item._id)" class="trash" xmlns="http://www.w3.org/2000/svg" width="30px" height="30px" fill="currentColor" viewBox="0 0 16 16"><path d="M5.5 5.5A.5.5 0 0 1 6 6v6a.5.5 0 0 1-1 0V6a.5.5 0 0 1 .5-.5m2.5 0a.5.5 0 0 1 .5.5v6a.5.5 0 0 1-1 0V6a.5.5 0 0 1 .5-.5m3 .5a.5.5 0 0 0-1 0v6a.5.5 0 0 0 1 0z"/><path d="M14.5 3a1 1 0 0 1-1 1H13v9a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V4h-.5a1 1 0 0 1-1-1V2a1 1 0 0 1 1-1H6a1 1 0 0 1 1-1h2a1 1 0 0 1 1 1h3.5a1 1 0 0 1 1 1zM4.118 4 4 4.059V13a1 1 0 0 0 1 1h6a1 1 0 0 0 1-1V4.059L11.882 4zM2.5 3h11V2h-11z"/></svg>
            </div>
        </div>

        <div class="push"><button @click="pushSupply" v-if="selectSupplyName != '' & itemsSupply.length > 0">{{ selectLanguage == "zh" ? "发送" : "Отправить"}}</button></div>
    </div>

    <ChangeLanguage @changeLanguage="setLanguage" />
    <ChangeBlankModal v-if="showChangeBlankModal" @closeModal="closeChangeBlankModal" :itemId="selectBlankId" :itemName="selectBlankName" @changedItem="updateItem"/>
    <AddSupplieModal v-if="showAddSupplieModal" @closeModal="showAddSupplieModal = false" @completedAddSupply="addSupply"/>
    <Notification :message="messageNotification" :status="statusNotification" />
</div>
</template>

<script>
// {}
import MainMenu from '../components/MainMenu.vue'
import ChangeLanguage from '../components/ChangeLanguage.vue'
import ChangeBlankModal from '../components/ChangeBlankModal.vue'
import AddSupplieModal from '../components/AddSupplieModal.vue'
import Notification from '../components/Notification.vue'


import {getHistoryOfSupplies} from "../api/getHistoryOfSupplies"
import {completeSupply} from "../api/completeSupply.js"
import {deleteItemSupply} from "../api/deleteItemSupply.js"
import {addBlankSupply} from "../api/addBlankSupply.js"
import {minusBlankSupply} from "../api/minusBlankSupply.js"
import {getAllSupplies} from '../api/getAllSupplies.js'
import {getItemsSupply} from '../api/getItemsSupply.js'
import {useRouter } from 'vue-router'
import {language} from "../getLanguage.js"
import {url} from "../api/url.js"


export default {
    components: {
        MainMenu,
        ChangeLanguage,
        ChangeBlankModal,
        AddSupplieModal,
        Notification
    },

    async created() {
        let dataSupplies = await getAllSupplies();
        if (!dataSupplies) {return}

        this.allSupplies = dataSupplies;
        console.log(this.allSupplies);
    },

    data() {
        return {
            allSupplies: [],
            selectSupplyName: "",
            itemsSupply: [],
            selectBlankId: null,
            selectBlankName: null,
            idChangeBlank: {},
            messageNotification: '',
            statusNotification: null,

            showChangeBlankModal: false,
            showAddSupplieModal: false,
            apiUrl: url,
            selectLanguage: language(),
            openMenu: false,
            router: useRouter(),
        }
    },
    
    computed: {
        selectSupplyID() {
            return this.allSupplies.find((supply) => supply.name == this.selectSupplyName)["_id"];
        }
    },
    
    methods: {
        isNumber(n) { return !isNaN(parseFloat(n)) && !isNaN(n - 0) }, // Не сам писал

        setLanguage() {
            this.selectLanguage = language()
        },
        
        openChangeBlankModal(itemId) {
            this.showChangeBlankModal = true;
            this.selectBlankId = itemId;
            this.selectBlankName = this.itemsSupply.find((item) => item._id == itemId).name;
        },
        
        closeChangeBlankModal() {
            this.showChangeBlankModal = false;
            this.selectBlank = null;
            this.selectBlankName = null;
        },

        async addBlank(idItem) {
            let changeBlank = +this.idChangeBlank[idItem]; 

            if (!this.isNumber(changeBlank)) {return} // Проверка на число "213" == true
            let changeItem = this.itemsSupply.find((item) => item._id == idItem);
            if (changeItem.ready_quantity + changeBlank > changeItem.required_quantity) {return}

            let data = await addBlankSupply(idItem, changeBlank);
            if (!data) {return};

            this.itemsSupply.find((item) => idItem == item._id).ready_quantity += changeBlank
            this.idChangeBlank[idItem] = "";
        },

        async minusBlank(idItem) {

            let changeBlank = +this.idChangeBlank[idItem]; 

            if (!this.isNumber(changeBlank)) {return} // Проверка на число "213" == true
            let changeItem = this.itemsSupply.find((item) => item._id == idItem);
            if (changeItem.ready_quantity - changeBlank < 0) {return}

            let data = await minusBlankSupply(idItem, changeBlank);
            if (!data) {return};

            this.itemsSupply.find((item) => idItem == item._id).ready_quantity -= changeBlank
            this.idChangeBlank[idItem] = "";
        },

        async deleteItem(idItem) {
            let data = await deleteItemSupply(idItem);
            this.messageNotification = data.message;
            this.statusNotification = data.status
            if (!data.status) {return};

           this.itemsSupply.splice(this.itemsSupply.indexOf((this.itemsSupply.find((item) => item._id == idItem))), 1)

        },

        updateItem(newCount) {
            this.itemsSupply.find((item) => item._id == this.selectBlankId).required_quantity = newCount;
        },

        async pushSupply() {
            let data = await completeSupply(this.selectSupplyID);
            this.messageNotification = data.message;
            this.statusNotification = data.status
            if (!data.status) {return};

            this.allSupplies.splice(this.allSupplies.indexOf(this.allSupplies.find((supply) => supply._id == this.selectSupplyID)), 1)
            this.selectSupplyName = "";
        },

        async downloadHistoryOfSupplies() {
            let data = await getHistoryOfSupplies();
            if (!data) {return}

            let element = document.createElement("a");
            element.href = data.url;
            element.download = data.fileName;
            element.click();
        },

        addSupply (nameNewSupply, idSupply) {
            this.allSupplies.push({_id: idSupply, name: nameNewSupply})
            console.log(this.allSupplies);
        }
    },
    watch: {
        async selectSupplyName() {
            if (this.selectSupplyName == "") {
                this.itemsSupply = [];
                return
            }

            let data = await getItemsSupply(this.selectSupplyID);
            if (!data) {return}

            this.itemsSupply = data;
        }
    }
}
</script>

<style scoped>

button {
    margin: 15px;
    padding: 10px;
    font-size: 18px;
    border-radius: 20px;
    background-color: #3a7fff;
    color: white;
    border-color: #8ab3ff;
    border-width: 1px;
}

header {
    width: 100vw;
    height: 10vh;
    background-color: #005bff;
    border-bottom: 3px solid #004ad3;
    
    display: flex;
    align-items: center;
}

.headerMenu {
    margin: 30px;
    color: white;
    font-size: 30px;
}

.arrow {
    display: inline;
    font-size: 20px;
}


select {
    max-width: 17vw;
    margin: 15px;
    padding: 10px 20px;
    font-size: 20px;
    border-radius: 20px;
    background-color: #347bff;
    color: white;
    border-color: #8ab3ff;
    border-width: 1px;
}
option {
    
    background-color: white;
}

.containerColumn {
    display: flex;
    flex-direction: column;
    justify-content: flex-start;
}

.containerRow {
    margin: 15px 0;

    display: flex;
    justify-content: center;
}
.name {
    width: 100px;
    margin: 40px 40px 10px 40px;
    padding: 10px 30px;
    text-align: center;
    font-size: 20px;
    background-color: #005bff;
    color: white;
    border: 2px solid #004ad3;
    border-radius: 25px;
}
.nameCategory {
    margin: 0;
}
.nameName {
    /* margin-left: 85px;
    margin-right: 85px; */
    margin-right: 130px;
}
.null {
    margin: 20px 40px;
    width: 130px;
}

img {
    margin: 0 40px;
    width: 130px;
    height: 130px;
}
.text {
    text-align: center;
    width: 164px;
    margin: 20px 40px;
    font-size: 20px;
}

.textName {
    text-align: left !important;
    width: 254px;
}


a {
    text-decoration: none;
}

.containerCounter {
    /* margin-left: 3px; */

    display: flex; 
    justify-content: flex-start;
    align-items: flex-start;
}

.counter {
    width: 100px;
    /* height: 30px; */
    /* padding: 0 15px; */
    padding: 5px;
    /* margin: 0 10px; */
    font-size: 15px;
    text-align: center;
}

.add {
    min-width: 81px !important;
    margin: 5px 5px 0 0px;
    padding: 5px;
    border: 2px solid black;
    border-radius: 7px;
    background-color: rgb(126, 211, 126);
    text-align: center;
    font-size: 15px;
    color: black;
}

.minus {
    min-width: 81px !important;
    margin: 5px;
    padding: 5px 14px;
    border: 2px solid black;
    border-radius: 7px;
    background-color: rgb(255, 105, 105);
    text-align: center;
    font-size: 15px;
    color: black;
}

.wrapper {
    display: flex;
    justify-content: center;
    align-items: center;
    position: relative;
}
.change {
    margin: 0;
    padding: 10px;
    font-size: 18px;
    border-radius: 20px;
    background-color: #3a7fff;
    color: white;
    border-color: #8ab3ff;
    border-width: 1px;
}

.trash {
    /* margin-top: 6.5px; */
    margin-left: 8px;
}
.trash:hover {
    color: rgb(255, 189, 68);
}

.textCount {
    margin-bottom: 10px;
}

.push {
    display: flex;
    justify-content: center;
}

.supply {
    color: black;
}

.ready {
    background-color: rgb(103, 204, 103);
}

.download {
    margin: 15px;
    padding: 10px 15px;
    font-size: 18px;
    border: 1px solid #6f9beb;
    border-radius: 20px;
    background-color: #2973fd;
    color: white;
}
</style>