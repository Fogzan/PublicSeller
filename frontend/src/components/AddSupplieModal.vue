<template>
    <div class="modal" @wheel.prevent @scroll.prevent>
        <div class="name">{{ selectLanguage == "zh" ? "添加交付" : "Добавить поставку"}}</div>

        <div class="container">

            <div class="column">
                <div class="nameInput">{{ selectLanguage == "zh" ? "名称" : "Название"}}</div>
            </div>

            <div class="column">
                <input v-model="nameSupply" type="text" :placeholder="selectLanguage == 'zh' ? '名称' : 'Название'">
            </div>

        </div>

        <button @click="addNewSupply">{{ selectLanguage == "zh" ? "保存" : "Сохранить"}}</button>
    </div>

    <div class="opacity" @click="$emit('closeModal')" @wheel.prevent @scroll.prevent></div>
    <Notification :message="messageNotification" :status="statusNotification" />
</template>

<script>
import Notification from './Notification.vue'

import {addSupply} from "../api/addSupply.js"

import {useRouter} from 'vue-router'
import {language} from "../getLanguage.js"

export default {
    components: {
        Notification
    },
    
    props: {
    },

    emits: {
        closeModal: null,
        completedAddSupply: null
    },

    created() {
        window.addEventListener("keydown", this.escClose);
    },

    unmounted() {
        window.removeEventListener("keydown", this.escClose);
    },

    data() {
        return {
            showMessage: false,
            nameSupply: "",
            messageNotification: '',
            statusNotification: null,

            selectLanguage: language(),
            router: useRouter()
        }
    },

    methods: {
        escClose(event) {
            if (event.key == "Escape") {
                this.$emit('closeModal');
            }
        },

        async addNewSupply() {
            let data = await addSupply(this.nameSupply);
            this.messageNotification = data.message;
            this.statusNotification = data.status
            if (!data.status) {return};
            
            this.$emit('completedAddSupply', this.nameSupply, data.supply_id)
            setTimeout(() => this.$emit('closeModal'), 5000)
        } 



    }
}
</script>


<style scoped>
.opacity {
    z-index: 900;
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
	opacity: 60%;
}

.modal {
    z-index: 999;
    position: fixed;
    left: 30vw;
    top: 35vh;
    width: 40vw;
    height: 30vh;
    background-color: white;
    border: 2px solid black;
    border-radius: 35px;

    display: flex;
    flex-direction: column;
    /* justify-content: space-evenly; */
    justify-content: flex-start;
    align-items: center;
}
.name {
    text-align: center;
    font-size: 32px;
    margin: 25px 25px 15px 25px;
}

input {
    margin: 5px 0;
    padding: 5px 5px 5px 15px;
    border-width: 2px;
    border-radius: 15px;
    font-size: 18px;
}
.nameInput {
    margin: 9px 0;
    font-size: 22px;
    text-align: right;
}

button {
    margin-top: 10px;
    padding: 10px;
    font-size: 18px;
    border-radius: 20px;
    background-color: #3a7fff;
    color: white;
    border-color: #8ab3ff;
    border-width: 2px;
}

.message {
    margin: 10px;
    font-weight: 600;
    font-size: 23px;
    color: green;
}

.container {
    /* margin-top: 15px;
    position: relative; */
    /* left: 100px; */
    /* margin-right: 15%; */
    /* margin: 15px 10% 0 10%; */
    /* width: 70%; */
    display: flex;
    justify-content: center;
    /* align-items: center; */
}
.column {
    margin: 15px 10px;
    display: flex;
    flex-direction: column;
    justify-content: flex-start;
    align-items: flex-end;
}
</style>