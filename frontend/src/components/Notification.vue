<template>
<div>
    <div class="notification" :class="{transform: active, error: status === false, success: status === true}">
        <div class="alert">Уведомление</div>
        <div class="message">{{ message }}</div>
        <svg class="close" @click="close" xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24"><path fill="none" stroke="currentColor" stroke-linecap="round" stroke-width="2" d="M20 20L4 4m16 0L4 20"></path></svg>
        <div class="progress" :class="{progressing: progressing}"></div>
    </div>
</div>
</template>

<script>
export default {
    props: {
        message: {
            type: String,
            required: true
        },
        status: {
            type: Boolean,
            required: false
        }
    },

    data() {
        return {
            active: false,
            progressing: false,
        }
    },

    methods: {
        close() {
            this.active = false;
            this.progressing = false;
        }
    },

    watch: {
        message: {
            handler() {
                if (this.message == '') {return}
                // console.log(this.message);
                // this.active = false;
                // this.progressing = false;

                setTimeout(() => {
                    this.active = true;
                    this.progressing = true;
                }, 300);

                setTimeout(() => {
                    this.active = false;
                    this.progressing = false;
                }, 5000)
            },
            deep: true
        }
    }
}
</script>

<style scoped>
.notification {
    max-width: 15vw;
    position: fixed;
    top: 25px;
    right: 30px;
    z-index: 100000000000000;
    padding: 20px;
    border: 1px solid black;
    border-radius: 12px;
    background: #f0f0f0;
    color: black;
    transform: translateX(calc(100% + 50px));
    transition: transform 0.5s cubic-bezier(0.68, -0.55, 0.265, 1.35);
}
.transform {
    transform: translateX(0px);
}

.alert {
    margin-bottom: 5px;
    font-size: 25px;
}

.close {
    position: absolute;
    top: 10px;
    right: 10px;
}

.message {
    position: relative;
    left: 8px;
}

.progress {
    position: absolute;
    left: 1.5%;
    bottom: 0;
    height: 3px;
    box-sizing: border-box;
    width: 97%;
    background-color: blue;
    transition: width 5s linear;
}

.progressing {
    width: 0%;
}

.error {
    background: #ff8989;
}

.success {
    background: #adffae;
}
</style>