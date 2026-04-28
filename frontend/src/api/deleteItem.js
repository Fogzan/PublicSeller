import {url} from "./url.js"
import {language} from "../getLanguage.js"

export let deleteItem = async function(idItem) {

    let selectLanguage = language();

    let response = await fetch(url + `/warehouse/${idItem}/`, {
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
        message: selectLanguage == "zh" ? "项目已成功删除" : "Товар успешно удален"
    }
} 
