import {url} from "./url.js"
import {language} from "../getLanguage.js"

export let addItem = async function(name, quantity, min_quantity, formDataImage) {

    let selectLanguage = language();

    let response = await fetch(url + `/warehouse/?name=${name}&quantity=${quantity}&min_quantity=${min_quantity}`, {
        method: "POST",
        headers: {
            'accept': 'application/json'
            // 'Content-Type': 'multipart/form-data'
        },
        body: formDataImage
    }) 

    let result = await response.json();

    if (!response.ok) {
        console.log(response);
        return {
            status: false,
            message: result.detail || (selectLanguage == "zh" ? "未知错误" : "Неизвестная ошибка")
        }
    };
    return {
        status: true,
        message: selectLanguage == "zh" ? "商品录入成功" : "Товар успешно добавлен"
    }
} 