<template>
<div>
    <header>
        <MainMenu v-if="openMenu" @closeMenu="openMenu = false" />
        <div class="headerMenu" @click="openMenu = true">{{ selectLanguage == "zh" ? "实体仓库" : "Физический склад"}}<div class="arrow"> ▼</div></div>
        <button class="addProduct" @click="router.push({name: 'AddProduct'})">{{ selectLanguage == "zh" ? "录入商品" : "Добавить товар"}}</button>
        <a class="download" @click.prevent="downloadReport">{{ selectLanguage == "zh" ? "下载报告" : "Скачать отчет"}}</a>
    </header>

    <div class="relative">
        <input class="search" v-model="textSearch" type="text" :placeholder="selectLanguage == 'zh' ? '搜索' : 'Поиск'">
        <svg class="searchSvg" version="1.1" id="Capa_1" xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" x="0px" y="0px" viewBox="0 0 56.966 56.966" style="enable-background:new 0 0 56.966 56.966;" xml:space="preserve"><path d="M55.146,51.887L41.588,37.786c3.486-4.144,5.396-9.358,5.396-14.786c0-12.682-10.318-23-23-23s-23,10.318-23,23 s10.318,23,23,23c4.761,0,9.298-1.436,13.177-4.162l13.661,14.208c0.571,0.593,1.339,0.92,2.162,0.92 c0.779,0,1.518-0.297,2.079-0.837C56.255,54.982,56.293,53.08,55.146,51.887z M23.984,6c9.374,0,17,7.626,17,17s-7.626,17-17,17 s-17-7.626-17-17S14.61,6,23.984,6z" fill="#000000" style="fill: rgb(158, 158, 158);"></path></svg>
    </div>

    <div class="containerColumn">

        <div class="containerRow nameCategory">

            <div class="null"></div>
            <div class="name nameName">{{ selectLanguage == "zh" ? "名称" : "Название"}}</div>
            <div class="name">{{ selectLanguage == "zh" ? "阈值（安全库存)" : "Порог"}}</div>
            <div class="name">{{ selectLanguage == "zh" ? "编辑" : "Количество"}}</div>
            <div class="name">{{ selectLanguage == "zh" ? "成品" : "Заготовки"}}</div>
            <div class="name">{{ selectLanguage == "zh" ? "次品" : "Брак"}}</div>
            <div class="name">{{ selectLanguage == "zh" ? "操作" : "Действия"}}</div>


        </div>

        <div class="containerRow" v-for="(item, index) of showItems" :key="index" :class="{alarm: item.quantity <= item.min_quantity}">

            <img :src="apiUrl + '/static/' + item.image_path" alt="Картинка товара">
            <div class="text textName">{{ item.name }}</div>
            <div class="text">{{ item.min_quantity }}</div>

            <div class="text">
                <div class="textCount">{{ item.quantity }}</div>
                <input class="counter" v-model="idChangeCount[item._id]" type="text" :placeholder="selectLanguage == 'zh' ? '数量' : 'Количество'"> 
                <div class="containerCounter">
                    <button class="add" @click="addAmount(item._id)">{{ selectLanguage == "zh" ? "增加" : "Добавить"}}</button>
                    <button class="minus" @click="minusAmount(item._id)">{{ selectLanguage == "zh" ? "减少" : "Отнять"}}</button>
                </div>
            </div>

            <div class="text">
                <div class="textCount">{{ item.blanks }}</div>
                <input class="counter" v-model="idChangeBlank[item._id]" type="text" :placeholder="selectLanguage == 'zh' ? '储备' : 'Заготовки'"> 
                <div class="containerCounter">
                    <button class="add" @click="addblank(item._id)">{{ selectLanguage == "zh" ? "增加" : "Добавить"}}</button>
                    <button class="minus" @click="minusBlank(item._id)">{{ selectLanguage == "zh" ? "重置" : "Сброc"}}</button>
                </div>
            </div>

            <div class="text">
                <div class="textCount">{{ item.defective }}</div>
                <input class="counter" v-model="idChangeDefective[item._id]" type="text" :placeholder="selectLanguage == 'zh' ? '次品' : 'Брак'"> 
                <div class="containerCounter">
                    <button class="add" @click="addDefective(item._id)">{{ selectLanguage == "zh" ? "增加" : "Добавить"}}</button>
                    <button class="minus" @click="minusDefective(item._id)">{{ selectLanguage == "zh" ? "减少" : "Отнять"}}</button>
                </div>
            </div>

            <div class="text wrapper">
                <button class="change" @click="openChangeItemModal(item)">{{ selectLanguage == "zh" ? "编辑" : "Изменить"}}</button>
                <svg class="trash" @click="openConfirmationDeleteItemModal(item)" xmlns="http://www.w3.org/2000/svg" width="30px" height="30px" fill="currentColor" viewBox="0 0 16 16"><path d="M5.5 5.5A.5.5 0 0 1 6 6v6a.5.5 0 0 1-1 0V6a.5.5 0 0 1 .5-.5m2.5 0a.5.5 0 0 1 .5.5v6a.5.5 0 0 1-1 0V6a.5.5 0 0 1 .5-.5m3 .5a.5.5 0 0 0-1 0v6a.5.5 0 0 0 1 0z"/><path d="M14.5 3a1 1 0 0 1-1 1H13v9a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V4h-.5a1 1 0 0 1-1-1V2a1 1 0 0 1 1-1H6a1 1 0 0 1 1-1h2a1 1 0 0 1 1 1h3.5a1 1 0 0 1 1 1zM4.118 4 4 4.059V13a1 1 0 0 0 1 1h6a1 1 0 0 0 1-1V4.059L11.882 4zM2.5 3h11V2h-11z"/></svg>
            </div>

        </div>
    </div>

    <Notification :message="messageNotification" :status="statusNotification" />
    <ChangeItemModal v-if="showChangeItemModal" @closeModal="closeChangeItemModal" :infoItem="selectItem" @changedItem="updateItem"/>
    <ConfirmationDeleteItemModal v-if="showConfirmationDeleteItemModal" @closeModal="closeConfirmationDeleteItemModal" :delItem="selectDeleteItem" @deletedItem="removeItem"/>
    <ChangeLanguage @changeLanguage="setLanguage" />
</div>
</template>

<script>
import MainMenu from '../components/MainMenu.vue';
import ChangeItemModal from '../components/ChangeItemModal.vue'
import ConfirmationDeleteItemModal from '../components/ConfirmationDeleteItemModal.vue'
import ChangeLanguage from '../components/ChangeLanguage.vue'
import Notification from '../components/Notification.vue'


import {useRouter } from 'vue-router'
import {language} from "../getLanguage.js"

import {getAllItems} from "../api/getAllItems.js"
import {addCount} from "../api/addCount.js"
import {minusCount} from "../api/minusCount.js"
import {addDefects} from "../api/addDefects.js"
import {minusDefects} from "../api/minusDefects.js"
import {getReport} from "../api/getReport.js"
import {addWorkpieces} from "../api/addWorkpieces.js"
import {removeWorkPieces} from "../api/removeWorkPieces.js"

import {url} from "../api/url.js"

export default {
    components: {
        MainMenu,
        ChangeItemModal,
        ConfirmationDeleteItemModal,
        ChangeLanguage,
        Notification
    },

    async created() {
        let data = await getAllItems();

        if (!data) return
        this.allItems = data;


        let data1 = await getReport();
        if (!data1) {return}

        this.reportUrl = data1.url;
        this.reportName = data1.fileName;
    },

    data() {
        return {
            selectItem: null,
            showChangeItemModal: false,
            selectDeleteItem: "",
            showConfirmationDeleteItemModal: false,
            allItems: [],
            idChangeCount: {},
            idChangeBlank: {},
            idChangeDefective: {},
            openMenu: false,
            textSearch: "",
            reportUrl: "",
            reportName: "",
            messageNotification: "",
            statusNotification: null,

            apiUrl: url,
            selectLanguage: language(),
            router: useRouter()
        }
    },

    computed: {
        showItems() {
            return this.allItems.filter((item) => item.name.trim().toLowerCase().includes(this.textSearch.trim().toLowerCase()));
        }
    },

    methods: {
        isNumber(n) { return !isNaN(parseFloat(n)) && !isNaN(n - 0) }, // Не сам писал

        async addAmount(idProduct) {
            let changeCount = this.idChangeCount[idProduct]; 
            if (!this.isNumber(changeCount)) {return} // Проверка на число

            let data = addCount(idProduct, +changeCount);
            if (!data) {return};
            this.allItems.find((item) => idProduct == item._id).quantity += +changeCount;
            this.idChangeCount[idProduct] = "";
        },

        async minusAmount(idProduct) {
            let changeCount = this.idChangeCount[idProduct]; 
            if (!this.isNumber(changeCount)) {return} // Проверка на число
            if (this.allItems.find((item) => item._id == idProduct).quantity - changeCount < 0) {return}

            let data = minusCount(idProduct, +changeCount);
            if (!data) {return};
            this.allItems.find((item) => idProduct == item._id).quantity -= +changeCount;
            this.idChangeCount[idProduct] = "";
        },

        openChangeItemModal(item) {
            this.selectItem = item;
            this.showChangeItemModal = true;
        },

        closeChangeItemModal() {
            this.selectItem = "";
            this.showChangeItemModal = false;
        },

        openConfirmationDeleteItemModal(item) {
            this.selectDeleteItem = item;
            this.showConfirmationDeleteItemModal = true;
        },

        closeConfirmationDeleteItemModal() {
            this.selectDeleteItem = "";
            this.showConfirmationDeleteItemModal = false;
        },

        updateItem(newItem) {
            this.allItems[this.allItems.findIndex ((item) => item._id == newItem._id)] = newItem;
        },

        removeItem(removedItem) {
            this.allItems.splice(this.allItems.findIndex((item) => item._id == removedItem._id), 1)
        },

        setLanguage() {
            this.selectLanguage = language()
        },

        async addblank(idProduct) {
            let changeBlank = this.idChangeBlank[idProduct]; 
            if (!this.isNumber(changeBlank)) {return} // Проверка на число "213" == true
            if (this.allItems.find((item) => item._id == idProduct).quantity - changeBlank < 0) {return}

            let data = await addWorkpieces(idProduct, +changeBlank);
            if (!data) {return};
            let item = this.allItems.find((item) => idProduct == item._id)
            item.quantity -= +changeBlank;
            item.blanks += +changeBlank;
            this.idChangeBlank[idProduct] = "";
        },

        async minusBlank(idProduct) {
            console.log();
            if (this.allItems.find((item) => idProduct == item._id).blanks == 0) {return};

            let data = await removeWorkPieces(idProduct);
            if (!data) {return};

            this.allItems.find((item) => idProduct == item._id).blanks = 0;
        },

        async addDefective(idProduct) {
            let changeDevective = this.idChangeDefective[idProduct]; 
            if (!this.isNumber(changeDevective)) {return} // Проверка на число

            let data = addDefects(idProduct, +changeDevective);
            if (!data) {return};
            this.allItems.find((item) => idProduct == item._id).defective += +changeDevective;
            this.idChangeDefective[idProduct] = "";
        },

        async minusDefective(idProduct) {
            let changeDevective = this.idChangeDefective[idProduct];
            if (!this.isNumber(changeDevective)) {return} // Проверка на число
            if (this.allItems.find((item) => item._id == idProduct).defective - changeDevective < 0) {return}

            let data = minusDefects(idProduct, +changeDevective);
            if (!data) {return};
            this.allItems.find((item) => idProduct == item._id).defective -= +changeDevective;
            this.idChangeDefective[idProduct] = "";
        },

        async downloadReport() {
            let data = await getReport();
            if (!data) {return}

            let element = document.createElement("a");
            element.href = data.url;
            element.download = data.fileName;
            element.click();
        }
    }, 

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

.containerColumn {
    display: flex;
    flex-direction: column;
    justify-content: flex-start;
}

.containerRow {
    margin: 15px 0 25px 0;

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
    margin-right: 100px;
}
.null {
    margin: 20px 40px;
    width: 147px;
}

img {
    margin: 0 40px;
    width: 147px;
    height: 147px;
}
.text {
    text-align: center;
    width: 164px;
    margin: 20px 40px;
    font-size: 20px;
}

.textName {
    width: 224px;
    text-align: left;
}

.containerCounter {
    display: flex; 
    justify-content: flex-start;
    align-items: flex-start;
}

.counter {
    width: 100px;
    padding: 5px;
    font-size: 15px;
    text-align: center;
}

.add {
    min-width: 81px !important;
    margin: 5px 5px 0 0px;
    padding: 5px;
    border-radius: 7px;
    background-color: rgb(126, 211, 126);
    text-align: center;
    font-size: 15px;
}

.minus {
    min-width: 81px !important;
    margin: 5px;
    padding: 5px 14px;
    border-radius: 7px;
    background-color: rgb(255, 105, 105);
    text-align: center;
    font-size: 15px;
}


.relative {
    position: relative;
    width: 100%;
}
.search {
    margin: 20px 0 0 25px;
    padding: 5px 20px;
    width: 20vw;
    font-size: 15px;
    background-color: rgb(229, 229, 229);
    border-radius: 15px;
}

.searchSvg {
    height: 22px;
    position: absolute;
    top: 23.5px;
    left: calc(20vw + 38px);
}

.addProduct {
    margin: 15px;
    padding: 10px;
    font-size: 18px;
    border-radius: 20px;
    background-color: #3a7fff;
    color: white;
    border-color: #8ab3ff;
    border-width: 1px;
}

.wrapper {
    display: flex;
    justify-content: center;
    align-items: center;
    position: relative;
}
.change {
    padding: 10px;
    font-size: 18px;
    border-radius: 20px;
    background-color: #3a7fff;
    color: white;
    border-color: #8ab3ff;
    border-width: 1px;
}
.alarm {
    background-color: rgb(255, 111, 111);
}

.trash {
    margin-left: 8px;
}

.trash:hover {
    color: rgb(255, 189, 68);
}

.textCount {
    margin-bottom: 10px;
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