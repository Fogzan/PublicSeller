import {url} from "./url.js"
import {language} from "../getLanguage.js"

export let completeSupply = async function(idSupply) {

    let selectLanguage = language();

    console.log(idSupply);
    let response = await fetch(url + `/supplies/${idSupply}/complete/`, {
        method: "POST",
    })

    let result = await response.json();

    if (!response.ok) {
        console.log(response);
        return {
            status: false,
            message: result.detail || (selectLanguage == "zh" ? "未知错误" : "Неизвестная ошибка")
        };
    };
    
    return {
        status: true,
        message: selectLanguage == "zh" ? "送货成功" : "Поставка успешно отправлена"
    }
} 