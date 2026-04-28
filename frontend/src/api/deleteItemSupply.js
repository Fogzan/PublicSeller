import {url} from "./url.js"
import {language} from "../getLanguage.js"

export let deleteItemSupply = async function(idItem) {

    let selectLanguage = language();

    let response = await fetch(url + `/supplies/products/${idItem}/`, {
        method: "DELETE",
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
        message: selectLanguage == "zh" ? "工件已成功取出" : "Заготовка успешно удалена"
    };
} 
