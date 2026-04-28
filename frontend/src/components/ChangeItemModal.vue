<template>
    <div class="modal" @wheel.prevent @scroll.prevent>
        <div class="name">{{ selectLanguage == "zh" ? "编辑商品" : "Изменение товара"}}</div>

        <div class="container">

            <div class="column">
                <div class="nameInput">{{ selectLanguage == "zh" ? "商品名称" : "Название товара"}}</div>
                <div class="nameInput">{{ selectLanguage == "zh" ? "最低阈值（最低安全库存)" : "Минимальный порог"}}</div>
                <div class="nameInput">{{ selectLanguage == "zh" ? "数量" : "Количество"}}</div>
            </div>

            <div class="column">
                <input v-model="changeItem.name" type="text" :placeholder="selectLanguage == 'zh' ? '商品名称' : 'Название товара'">
                <input v-model="changeItem.min_quantity" type="text" :placeholder="selectLanguage == 'zh' ? '最低阈值（最低安全库存)' : 'Минимальный порог'">
                <input v-model="changeItem.quantity" type="text" :placeholder="selectLanguage == 'zh' ? '数量' : 'Количество'">
            </div>

        </div>

        <button @click="saveChangeItem">{{ selectLanguage == "zh" ? "保存" : "Сохранить"}}</button>
        <!-- <div class="message" v-if="showMessage">{{ selectLanguage == "zh" ? "商品修改成功" : "Товар успешно изменен"}}</div> -->
    </div>

    <div class="opacity" @click="$emit('closeModal')" @wheel.prevent @scroll.prevent></div>
    <Notification :message="messageNotification" :status="statusNotification" />
</template>

<script>
import Notification from './Notification.vue'


import {useRouter} from 'vue-router'
import {language} from "../getLanguage.js"

import {updateItem} from "../api/updateItem.js"

export default {
    components: {
        Notification
    },

    props: {
        infoItem: {
            type: Object,
            required: true
        }
    },

    emits: {
        closeModal: null,
        changedItem: null
    },

    created() {
        window.addEventListener("keydown", this.escClose);
        this.changeItem.name = this.infoItem.name;
        this.changeItem.quantity = this.infoItem.quantity;
        this.changeItem.min_quantity = this.infoItem.min_quantity;
    },

    unmounted() {
        window.removeEventListener("keydown", this.escClose);
    },

    data() {
        return {
            changeItem: {
                "name": "",
                "quantity": "",
                "min_quantity": "",
            },
            showMessage: false,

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

        completion() {
            this.showMessage = false;
            this.$emit('closeModal');
        },

        async saveChangeItem() {
            if (this.changeItem.name == this.infoItem.name & this.changeItem.quantity == this.infoItem.quantity & this.changeItem.min_quantity == this.infoItem.min_quantity) {return}
            
            let data = await updateItem(this.infoItem._id, this.changeItem);
            this.messageNotification = data.message;
            this.statusNotification = data.status
            if (!data.status) {return};

            this.$emit('changedItem', data.result);
            

            setTimeout(this.completion, 5100);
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
    top: 30vh;
    width: 40vw;
    height: 40vh;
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
    font-size: 32px;
    margin: 25px;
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
    margin-top: 20px;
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