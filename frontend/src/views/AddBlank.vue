<template>
<div>
    <header>
        <MainMenu v-if="openMenu" @closeMenu="openMenu = false" />
        <div class="headerMenu" @click="openMenu = true">{{ selectLanguage == "zh" ? "菜单" : "Меню"}} <div class="arrow"> ▼</div></div>

        <select v-model="selectSupplyName">
            <option disabled value="">{{ selectLanguage == "zh" ? "选择交付" : "Выбрать поставку"}}</option>
            <option class="supply" v-for="(supply, index) of allSupplies" :key="index">{{supply.name}}</option>
        </select>

    </header>

    <div class="relative">
        <input class="search" v-model="textSearch" type="text" :placeholder="selectLanguage == 'zh' ? '搜索' : 'Поиск'">
        <svg class="searchSvg" version="1.1" id="Capa_1" xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" x="0px" y="0px" viewBox="0 0 56.966 56.966" style="enable-background:new 0 0 56.966 56.966;" xml:space="preserve"><path d="M55.146,51.887L41.588,37.786c3.486-4.144,5.396-9.358,5.396-14.786c0-12.682-10.318-23-23-23s-23,10.318-23,23 s10.318,23,23,23c4.761,0,9.298-1.436,13.177-4.162l13.661,14.208c0.571,0.593,1.339,0.92,2.162,0.92 c0.779,0,1.518-0.297,2.079-0.837C56.255,54.982,56.293,53.08,55.146,51.887z M23.984,6c9.374,0,17,7.626,17,17s-7.626,17-17,17 s-17-7.626-17-17S14.61,6,23.984,6z" fill="#000000" style="fill: rgb(158, 158, 158);"></path></svg>
    </div>

    <div class="containerColumn">

        <div class="containerRow nameCategory">

            <div class="null"></div>
            <div class="name nameName">{{ selectLanguage == "zh" ? "名称" : "Название"}}</div>
            <div class="name">{{ selectLanguage == "zh" ? "库存数量" : "Количество на складе"}}</div>
            <div class="name">{{ selectLanguage == "zh" ? "操作" : "Действия"}}</div>


        </div>

        <div class="containerRow" v-for="(item, index) of showItems" :key="index">

            <img :src="apiUrl + '/static/' + item.image_path" alt="Картинка товара">
            <div class="text textName">{{ item.name }}</div>
            <div class="text">{{ item.quantity }}</div>
            <div class="text"><button class="change" :disabled="selectSupplyName == ''" @click="openAddBlankModal(item)">{{ selectLanguage == "zh" ? "添加到交付" : "В поставку"}}</button></div>

        </div>
    </div>

    <AddBlankModal v-if="showAddBlankModal" @closeModal="closeAddBlankModal" :idSupply="selectSupplyID" :supplyName="selectSupplyName" :item="selectItem"/>
    <ChangeLanguage @changeLanguage="setLanguage" />
</div>
</template>

<script>
import MainMenu from '../components/MainMenu.vue'
import ChangeLanguage from '../components/ChangeLanguage.vue'
import AddBlankModal from '../components/AddBlankModal.vue'

import {useRouter } from 'vue-router'
import {language} from "../getLanguage.js"

import {getAllSupplies} from '../api/getAllSupplies.js'
import {getAllItems} from "../api/getAllItems.js"
import {url} from "../api/url.js"

export default {
    components: {
        MainMenu,
        ChangeLanguage,
        AddBlankModal
    },

    async created() {

        let data = await getAllItems();
        if (!data) return
        this.allItems = data;

        let dataSupplies = await getAllSupplies();
        if (!dataSupplies) {return}
        this.allSupplies = dataSupplies;

        // this.allItems.forEach(item => {
        //     this.idChangeCount[item._id] = "";
        // });
    },

    data() {
        return {
            allItems: [],
            allSupplies: [],
            textSearch: "",
            selectSupplyName: "",
            selectItem: null,
            
            showAddBlankModal: false,
            openMenu: false,
            apiUrl: url,
            selectLanguage: language(),
            router: useRouter()
        }
    },

    computed: {
        showItems() {
            return this.allItems.filter((item) => item.name.trim().toLowerCase().includes(this.textSearch.trim().toLowerCase()));
        },

        selectSupplyID() {
            return this.allSupplies.find((supply) => supply.name == this.selectSupplyName)["_id"];
        }
    },

    methods: {
        isNumber(n) { return !isNaN(parseFloat(n)) && !isNaN(n - 0) }, // Не сам писал

        setLanguage() {
            this.selectLanguage = language()
        },

        openAddBlankModal(item) {
            this.showAddBlankModal = true;
            this.selectItem = item;
        },

        closeAddBlankModal() {
            this.showAddBlankModal = false;
            this.selectItem = null;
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
    /* margin-left: 85px;
    margin-right: 85px; */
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

.supply {
    color: black;
}
</style>