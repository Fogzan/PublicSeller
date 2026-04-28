import {url} from "./url.js"
import {language} from "../getLanguage.js"

export let updateItemSupplay = async function(idItem, changeCount) {

    let selectLanguage = language();

    let response = await fetch(url + `/supplies/products/${idItem}/required-quantity`, {
        method: "PUT",
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({"required_quantity": changeCount})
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
        message: selectLanguage == "zh" ? "钢坯已成功改装" : "Заготовка успешно изменена"
    };
} 

