<template>
    <div class="modal" @wheel.prevent @scroll.prevent>
        <div class="name">{{ selectLanguage == "zh" ? "删除商品" : "Удаление товара"}}</div>
        <div class="nameItem">{{ delItem.name }}</div>
        <button @click="removeItem">{{ selectLanguage == "zh" ? "确认删除" : "Удалить"}}</button>
    </div>
    <div class="opacity" @click="$emit('closeModal')" @wheel.prevent @scroll.prevent></div>
    <Notification :message="messageNotification" :status="statusNotification" />
</template>

<script>
import Notification from './Notification.vue'

import {useRouter} from 'vue-router'
import {language} from "../getLanguage.js"

import {deleteItem} from "../api/deleteItem.js"

export default {

    components: {
        Notification
    },

    props: {
        delItem: {
            type: Object,
            required: true
        }
    },

    emits: {
        closeModal: null,
        deletedItem: null
    },

    created() {
        window.addEventListener("keydown", this.escClose);
    },

    unmounted() {
        window.removeEventListener("keydown", this.escClose);
    },

    data() {
        return { 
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

        async removeItem() {
            let data = await deleteItem(this.delItem._id);
            this.messageNotification = data.message;
            this.statusNotification = data.status
            if (!data.status) {return};

            this.$emit('deletedItem', this.delItem);

            setTimeout(() => this.$emit('closeModal'), 5100);
        }
    }
}
</script>


<style scoped>
.opacity {
    /* z-index: 1; */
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

.modal {
    z-index: 1;
    position: fixed;
    left: 30vw;
    top: 35vh;
    width: 30vw;
    min-height: 30vh;
    background-color: white;
    border: 2px solid black;
    border-radius: 35px;

    display: flex;
    flex-direction: column;
    /* justify-content: space-evenly; */
    justify-content: space-evenly;
    align-items: center;
}

.name {
    font-size: 32px;
    margin: 25px 0 5px 0;
}

button {
    margin-top: 20px;
    margin-bottom: 20px;
    padding: 10px;
    font-size: 18px;
    border-radius: 20px;
    background-color: #3a7fff;
    color: white;
    border-color: #8ab3ff;
    border-width: 2px;
}

.nameItem {
    width: 70%;
    font-size: 20px;
    margin: 10px;
}
</style>