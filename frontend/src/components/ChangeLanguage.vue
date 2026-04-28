<template>
    <div class="custom-select-wrapper">
      <div 
        class="custom-select"
        :style="selectStyles"
        @click="isOpen = !isOpen"
      >
        <img 
          :src="selectedOption.flag" 
          width="20" 
          height="15"
          class="flag-icon"
        />
        {{ selectedOption.text }}
        <span class="arrow">▼</span>
      </div>
  
      <ul 
        v-if="isOpen" 
        class="custom-options"
        :style="dropdownStyles"
      >
        <li 
          v-for="option in options" 
          :key="option.value"
          @click="selectOption(option)"
          class="custom-option"
        >
          <img 
            :src="option.flag" 
            width="20" 
            height="15"
            class="flag-icon"
          />
          {{ option.text }}
        </li>
      </ul>
    </div>
  </template>


<script>
// import {language} from "../getLanguage.js"

// export default {
//     emits: {
//         changeLanguage: null
//     },

//     created() {
//         if (!language()) {
//             localStorage.setItem("language", "ru");
//         }
//     },

//     data() {
//         return {
//             selectLanguage: language(),
//         }
//     },

//     watch: {
//         selectLanguage() {
//             localStorage.setItem("language", this.selectLanguage);
//             this.$emit("changeLanguage")
//         }
//     }
// }

// localStorage.clear()
import {language} from "../getLanguage.js"

export default {
    emits: {
        changeLanguage: null
    },
    created() {
        this.selectedOption = this.options.find((lang) => lang.value == language()) || { 
            text: 'Русский', 
            value: 'ru', 
            flag: 'https://flagcdn.com/w20/ru.png' 
        };
    },
  data() {
    return {
      isOpen: false,
      selectLanguage: language(),
      selectedOption: null,
      options: [
        { text: 'Русский', value: 'ru', flag: 'https://flagcdn.com/w20/ru.png' },
        { text: '中国', value: 'zh', flag: 'https://flagcdn.com/w20/cn.png' }
      ],
      selectStyles: {
        position: 'absolute',
        top: 'calc(5vh - 35px)',
        right: '10px',
        margin: '15px',
        padding: '10px 20px',
        fontSize: '20px',
        borderRadius: '20px',
        backgroundColor: '#347bff',
        color: 'white',
        border: '1px solid #8ab3ff',
        cursor: 'pointer',
        display: 'flex',
        alignItems: 'center',
        gap: '10px'
      },
      dropdownStyles: {
        position: 'absolute',
        top: 'calc(5vh + 15px)',
        right: '10px',
        width: 'calc(100% - 30px)',
        maxWidth: '200px',
        backgroundColor: 'white',
        borderRadius: '10px',
        border: '1px solid #ddd',
        boxShadow: '0 2px 5px rgba(0,0,0,0.2)',
        zIndex: '1000'
      }
    }
  },
  methods: {
    selectOption(option) {
        this.selectedOption = option;
        this.selectLanguage = option.value;
        this.isOpen = false;

        localStorage.setItem("language", this.selectLanguage);
        this.$emit("changeLanguage")
    }
  },
  mounted() {
    // Закрывать при клике вне селекта
    document.addEventListener('click', (e) => {
      if (!this.$el.contains(e.target)) {
        this.isOpen = false;
      }
    });
  }
}
</script>

<style scoped>
/* select {
    position: absolute;
    top: calc(5vh - 35px);
    right: 10px;
    margin: 15px;
    padding: 10px 20px;
    font-size: 20px;
    border-radius: 20px;
    background-color: #347bff;
    color: white !important;
    border-color: #8ab3ff;
    border-width: 1px;
} */

/* option {
    position: relative;
    background-color: white;
} */
/* .selectLanguage {
    position: absolute;
    top: calc(5vh - 35px);
    right: 10px;
} */

/* .language {
    color: black;
} */

/* svg {
    width: 100px;
    height: 100px;
    position: relative;
    right: 0;
    top: 0;
} */

.custom-select-wrapper {
    /* position: relative; */
  user-select: none;
}

.custom-options {
  list-style: none;
  padding: 0;
  margin: 0;
}

.custom-option {
  padding: 10px 20px;
  display: flex;
  align-items: center;
  gap: 10px;
  cursor: pointer;
}

.custom-option:hover {
  background-color: #f0f0f0;
}

.flag-icon {
  object-fit: cover;
  border: 1px solid #eee;
}

.arrow {
  margin-left: auto;
  font-size: 12px;
  transition: transform 0.2s;
}

.custom-select[aria-expanded="true"] .arrow {
  transform: rotate(180deg);
}
</style>