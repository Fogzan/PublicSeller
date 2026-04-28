<template>
    <div class="modal" @wheel.prevent @scroll.prevent>
        <div class="name">{{ selectLanguage == "zh" ? "添加条形码" : "Добавить штрих-код"}}</div>
        <input type="file" accept=".pdf" ref="inputImage">
        <button @click="addingBarcode">{{ selectLanguage == "zh" ? "添加" : "Добавить"}}</button>
        <div class="message" v-if="showMessage">{{ selectLanguage == "zh" ? "条形码添加成功" : "Штрихкод успешно добавлен"}}</div>
    </div>
    <div class="opacity" @click="$emit('closeModal')" @wheel.prevent @scroll.prevent></div>
</template>

<script>
import {useRouter} from 'vue-router'
import {language} from "../getLanguage.js"

import {addBarcode} from "../api/addBarcode.js"

export default {
    props: {
        idProduct: {
            type: String,
            required: true
        }
    },

    emits: {
        closeModal: null,
        addedBarcode: null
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

        async addingBarcode() {
            let fileBarcode = this.$refs.inputImage.files[0];
            let formDataBarcode = new FormData();
            formDataBarcode.append("file", fileBarcode);

            let data = await addBarcode(this.idProduct, formDataBarcode);
            if (!data) {return}

            this.$emit('addedBarcode', this.idProduct, data);
            this.showMessage = Boolean(data);

            setTimeout(this.completion, 1000);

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
    font-size: 30px;
    margin: 25px;
}
input {
    margin-top: 15px;
    /* width: auto; */
    /* max-width: 30%; */
    padding: 5px 5px 5px 15px;
    border-radius: 15px;
    font-size: 18px;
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
    font-size: 20px;
    color: green;
}
</style>