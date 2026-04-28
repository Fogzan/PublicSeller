import {url} from "./url.js"
import {language} from "../getLanguage.js"

export let addItemToSupply = async function(supply_id, product_id, required_quantity) {

    let selectLanguage = language();

    let response = await fetch(url + "/supplies/products/", {
        method: "POST",
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({
            "supply_id": supply_id,
            "product_id": product_id,
            "required_quantity": +required_quantity,
            "ready_quantity": 0
        })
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
        message: selectLanguage == "zh" ? "产品已成功添加到交货中" : "Товар успешно добавлен в поставку"
    }
} 