import {url} from "./url.js"

export let getHistoryOfSupplies = async function() {
    let response = await fetch(url + `/supplies/export-to-excel`, {
        method: "POST",
        headers: {
            'Content-Type': 'application/json'
        },
    });

    if (!response.ok) {
        console.log(response);
        return null
    }

    let blob = await response.blob();

    // let headers = response.headers;
    // console.log(headers);
    // let nowDate = new Date()
    // let date = `${nowDate.getDate()}.${nowDate.getMonth() + 1}.${nowDate.getFullYear()}`;
    return {
        "url": URL.createObjectURL(blob),
        "fileName": `История_поставок_${new Date().toLocaleDateString('ru-RU')}.xlsx`
    }
}