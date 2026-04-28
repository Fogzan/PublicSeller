<template>
<div>
    <header>
        <MainMenu v-if="openMenu" @closeMenu="openMenu = false" />
        <div class="headerMenu" @click="openMenu = true">{{ selectLanguage == "zh" ? "Ozon仓库" : "Склад OZON"}}<div class="arrow"> ▼</div></div>

        <select v-model="selectNameShop">
            <option disabled value="">{{ selectLanguage == "zh" ? "	店铺列表" : "Магазины"}}</option>
            <option class="shop" v-for="(shop, index) of allShop" :key="index">{{shop.name}}</option>
        </select>
        

        <button @click="router.push({name: 'AddShop'})">{{ selectLanguage == "zh" ? "	添加店铺" : "Добавить магазин"}}</button>
    </header>

    <div class="containerColumn">

        <div class="containerRow nameCategory">
            <div class="null"></div>
            <div class="name nameName">{{ selectLanguage == "zh" ? "名称" : "Название"}}</div>
            <div class="name">{{ selectLanguage == "zh" ? "库存" : "Остаток"}}</div>
            <div class="name">{{ selectLanguage == "zh" ? "	条形码" : "Штрих-код"}}</div>
        </div>

        <div class="containerRow" v-for="(product, index) of allProductsShop" :key="index">
            <img :src="product.images" alt="Картинка товара">
            <div class="text textName">
                <div class="nameProduct">{{ product.name }}</div>
                <div class="sku">SKU {{ product.sku }}</div>
            </div>
            <div class="text">{{product.stock}}</div>
            <a class="text barcode"  :href="apiUrl + '/static/' + product.barcode" v-if="product.barcode != ''" target="_blank">{{ selectLanguage == "zh" ? "	查看条形码" : " Отркыть штрихкод"}}</a>
            <a class="text barcode"  v-if="product.barcode == ''" @click="openBarcodeModal(product.product_id)">{{ selectLanguage == "zh" ? "添加条形码" : " Добавить штрихкод"}}</a>
        </div>

        <BarcodeModal v-if="showBarcodeModal" @closeModal="closeBarcodeModal" @addedBarcode="newBarcode" :idProduct="idProductForBarcode" />
    </div>

    <ChangeLanguage @changeLanguage="setLanguage" />
</div>
</template>

<script>
// {}
import MainMenu from '../components/MainMenu.vue'
import BarcodeModal from '../components/BarcodeModal.vue'
import ChangeLanguage from '../components/ChangeLanguage.vue'


import {useRouter } from 'vue-router'
import {language} from "../getLanguage.js"
import {url} from "../api/url.js"

import {getAllShop} from "../api/getAllShop.js"
import {getProductsShop} from "../api/getProductsShop.js"
import {getProductsShopFast} from "../api/getProductsShopFast.js"


export default {
    components: {
        MainMenu,
        BarcodeModal,
        ChangeLanguage
    },

    async created() {
        let data = await getAllShop();
        if (!data) {return};

        this.allShop = data;

        this.subcribeToUpdateProduct = setInterval(this.updateProduct, 60000);
    },

    unmounted() {
        clearInterval(this.subcribeToUpdateProduct);
    },

    data() {
        return {
            subcribeToUpdateProduct: null,
            allShop: [],
            allProductsShop: [],
            selectNameShop: "",

            showBarcodeModal: false,
            idProductForBarcode: "",

            haveBarcode: false,

            apiUrl: url,
            selectLanguage: language(),
            openMenu: false,
            router: useRouter(),
        }
    },
    
    methods: {
        async updateProduct() {
            if (!this.selectNameShop) {return}

            let data = await getProductsShop(this.selectNameShop);
            if (!data) {return};

            this.allProductsShop = data;
        },

        openBarcodeModal(id) {
            this.showBarcodeModal = true;
            this.idProductForBarcode = id.toString();
        },

        closeBarcodeModal() {
            this.showBarcodeModal = false; 
            this.idProductForBarcode = ''
        },

        newBarcode(idProduct, pathBarcode) {
            this.allProductsShop.find((product) => idProduct == product.product_id).barcode = pathBarcode;
        },

        setLanguage() {
            this.selectLanguage = language()
        }
    },

    watch: {
        async selectNameShop() {
            if (!this.selectNameShop) {return}

            let data = await getProductsShopFast(this.selectNameShop);
            if (!data) {return};

            this.allProductsShop = data;
        },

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
    margin: 30px;
    color: white;
    font-size: 30px;
}

.arrow {
    display: inline;
    font-size: 20px;
}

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

select {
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
.shop {
    color: black;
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
    width: 254px;
}

.barcode {
    color: rgb(0, 0, 255);
}

.nameProduct {
    text-align: left;
}

.sku {
    margin: 7px 0 0 0;
    font-size: 18px;
    text-align: left;
    color: gray;
}

a {
    text-decoration: none;
}
</style>