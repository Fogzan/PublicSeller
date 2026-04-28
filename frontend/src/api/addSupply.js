import {url} from "./url.js"
import {language} from "../getLanguage.js"

export let addSupply = async function(nameSupply) {

    let selectLanguage = language();

    let response = await fetch(url + "/supplies/", {
        method: "POST",
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({"name": nameSupply})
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
        message: selectLanguage == "zh" ? "已成功添加可交付成果" : "Поставка успешно добавлена",
        supply_id: result.supply_id
    }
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
