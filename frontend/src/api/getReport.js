import {url} from "./url.js"

export let getReport = async function() {
    let response = await fetch(url + `/warehouse/export-to-excel/`, {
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
        "fileName": `Отчет_о_товаре_склада_офис_${new Date().toLocaleDateString('ru-RU')}.xlsx`
    }
}