import {url} from "./url.js"
import {language} from "../getLanguage.js"

export let updateItem = async function(idItem, chageItem) {

    let selectLanguage = language();

    let response = await fetch(url + `/warehouse/${idItem}/`, {
        method: "PUT",
        headers: {
            // 'accept': 'application/json'
            'Content-Type': 'application/json'
        },
        body: JSON.stringify(chageItem)
    })
    
    let result = await response.json();

    console.log(result);
    if (!response.ok) {
        console.log(response);
        return {
            status: false,
            message: result.detail || (selectLanguage == "zh" ? "~" : "Неизвестная ошибка")
        };
    };
    
    return {
        status: true,
        message: selectLanguage == "zh" ? "商品修改成功" : "Товар успешно изменен",
        result: result
    };
} 
