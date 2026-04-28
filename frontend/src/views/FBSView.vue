<template>
<div>
    <header>
        <MainMenu v-if="openMenu" @closeMenu="openMenu = false" />
        <div class="headerMenu" @click="openMenu = true">{{ selectLanguage == "zh" ? "FBS " : "FBS "}}<div class="arrow"> ▼</div></div>
    </header>

    <div class="containerColumn">

        <div class="containerRow nameCategory">
            <div class="null"></div>
            <div class="name nameName">{{ selectLanguage == "zh" ? "名称" : "Название"}}</div>
            <div class="name">{{ selectLanguage == "zh" ? "FBS" : "FBS"}}</div>
            <!-- <div class="name">{{ selectLanguage == "zh" ? "	条形码" : "Штрих-код"}}</div> -->
        </div>

        <div v-for="(shop, index) of allShop" :key="index">
            <div v-if="allFBSShop[shop.name]" class="shop">
                <div class="shopName">{{ shop.name }}</div>
                <div class="containerRow" v-for="(product, index) of allFBSShop[shop.name]" :key="index" :class="{'alarm' : product.reserved_fbs >= 5}">
                    <img :src="product.images" alt="Картинка товара">
                    <div class="text textName">
                        <div class="nameProduct">{{ product.name }}</div>
                        <div class="sku">SKU {{ product.sku }}</div>
                    </div>
                    <div class="text">{{product.reserved_fbs}}</div>
                    <!-- <a class="text barcode"  :href="'http://192.168.0.218:8000/static/' + product.barcode" v-if="product.barcode != ''" target="_blank">{{ selectLanguage == "zh" ? "	查看条形码" : " Отркыть штрихкод"}}</a>
                    <a class="text barcode"  v-if="product.barcode == ''" @click="openBarcodeModal(product.product_id)">{{ selectLanguage == "zh" ? "添加条形码" : " Добавить штрихкод"}}</a> -->
                </div>
            </div>
        </div>
            
        </div>
        
    <!-- <BarcodeModal v-if="showBarcodeModal" @closeModal="closeBarcodeModal" @addedBarcode="newBarcode" :idProduct="idProductForBarcode" /> -->
    <ChangeLanguage @changeLanguage="setLanguage" />
</div>
</template>

<script>
import MainMenu from '../components/MainMenu.vue'
import BarcodeModal from '../components/BarcodeModal.vue'
import ChangeLanguage from '../components/ChangeLanguage.vue'


import {useRouter } from 'vue-router'
import {language} from "../getLanguage.js"

import {getAllShop} from "../api/getAllShop.js"
import {getReservedFBS} from "../api/getReservedFBS.js"
import {getReservedFBSFast} from "../api/getReservedFBSFast.js"


export default {
    components: {
        MainMenu,
        BarcodeModal,
        ChangeLanguage
    },

    async created() {
        let dataShop = await getAllShop();
        if (!dataShop) {return};
        this.allShop = dataShop;

        this.allShop.forEach(async (shop) => {
            let dataFBS = await getReservedFBSFast(shop.name);
            // Проверка как в this.updateFBS не нужна, тк при отсутсвии this.allFBSShop[shop.name] и так будет пустым
            if (!dataFBS) {return}

            this.allFBSShop[shop.name] = dataFBS;
        })

        this.subcribeToUpdateProduct = setInterval(this.updateFBS, 60000);
    },

    unmounted() {
        clearInterval(this.subcribeToUpdateProduct);
    },

    data() {
        return {
            subcribeToUpdateProduct: null,
            allShop: [],
            allFBSShop: {},

            showBarcodeModal: false,
            idProductForBarcode: "",
            haveBarcode: false,

            selectLanguage: language(),
            openMenu: false,
            router: useRouter(),
        }
    },
    
    methods: {
        async updateFBS() {
            this.allShop.forEach(async (shop) => {
                let dataFBS = await getReservedFBS(shop.name);

                if (dataFBS == "No products found for this shop") {
                    this.allFBSShop[shop.name] = '';
                    return
                }

                this.allFBSShop[shop.name] = dataFBS;
        })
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

.shop {
    margin: 10px 0;
    background-color: rgb(245, 253, 253);
    border-top: 3px solid #8ab3ff;
    border-bottom: 3px solid #8ab3ff;
}

.shopName {
    position: absolute;
    font-size: 25px;
    margin: 30px 0 0 50px;
}

.alarm {
    background-color: rgb(255, 123, 123);
}
</style>