import {url} from "./url.js"
import {language} from "../getLanguage.js"

export let addShop = async function(newShop) {

    let selectLanguage = language();

    let response = await fetch(url + "/api_keys/", {
        method: "POST",
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify(newShop)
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
        message: selectLanguage == "zh" ? "店铺添加成功" : "Магазин успешно добавлен"
    };
} 







// export let authorization = async function(user) {
//     let response = await fetch(url + "/test-user", {
//         method: "POST",
//         headers: {
//             'Content-Type': 'application/json'
//         },
//         body: JSON.stringify(user)
//     })
//     let result = await response.json();
