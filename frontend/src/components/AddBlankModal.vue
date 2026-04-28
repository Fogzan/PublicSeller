<template>
    <div class="modal" @wheel.prevent @scroll.prevent>
        <div class="name">
            {{ selectLanguage == "zh" ? "添加。" : "Добавить"}}
            <div class="inline item">{{ item.name }}</div>
            {{ selectLanguage == "zh" ? "添加到" : "в"}}
            <div class="inline">{{ supplyName }}</div>
        </div>

        <div class="container">

            <div class="column">
                <div class="nameInput">{{ selectLanguage == "zh" ? "交货所需数量" : "Необходимое количество для поставки"}}</div>
            </div>

            <div class="column">
                <input type="text" v-model="requiredCount" :placeholder="selectLanguage == 'zh' ? '数量' : 'Количество'">
            </div>

        </div>

        <button @click="saveItemInSupply" >{{ selectLanguage == "zh" ? "保存" : "Сохранить"}}</button>
    </div>

    <div class="opacity" @click="$emit('closeModal')" @wheel.prevent @scroll.prevent></div>
    <Notification :message="messageNotification" :status="statusNotification" />
</template>

<script>
import Notification from './Notification.vue'

import {addItemToSupply} from "../api/addItemToSupply.js"
import {useRouter} from 'vue-router'
import {language} from "../getLanguage.js"

export default {
    components: {
        Notification
    },

    props: {
        idSupply: {
            type: String,
            required: true
        },

        supplyName: {
            type: String,
            required: true
        },

        item: {
            type: Object,
            required: true
        },
    },

    emits: {
        closeModal: null,
    },

    created() {
        window.addEventListener("keydown", this.escClose);
    },

    unmounted() {
        window.removeEventListener("keydown", this.escClose);
    },

    data() {
        return {
            requiredCount: null,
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

        async saveItemInSupply() {
            if (!this.idSupply || !this.item._id || !(+this.requiredCount)) {return}

            let data = await addItemToSupply(this.idSupply, this.item._id, +this.requiredCount);
            this.messageNotification = data.message;
            this.statusNotification = data.status
            if (!data.status) {return};

            this.showMessage = true;
            setTimeout(this.completion, 5100)
        }


        // async saveChangeItem() {
        //     if (this.changeItem.name == this.infoItem.name & this.changeItem.quantity == this.infoItem.quantity & this.changeItem.min_quantity == this.infoItem.min_quantity) {return}
            
        //     let data = await updateItem(this.infoItem._id, this.changeItem);
        //     if (!data) {return}

        //     this.$emit('changedItem', data);
        //     this.showMessage = Boolean(data)

        //     setTimeout(this.completion, 1000);
        // }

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
    left: 25vw;
    top: 30vh;
    width: 50vw;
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
    text-align: center;
    font-size: 25px;
    margin: 40px 30px 30px 30px;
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
    margin: 30px;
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
.inline {
    display: inline;
    color: rgb(248, 0, 0);
}

</style>