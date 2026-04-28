import {url} from "./url.js"

export let addBarcode = async function(idProduct, fileBarcode) {
    console.log(fileBarcode);
    let response = await fetch(url + `/products/${idProduct}/barcode/`, {
        method: "PUT",
        headers: {
            'accept': 'application/json'
            // 'Content-Type': 'multipart/form-data'
        },
        body: fileBarcode
    })
    if (!response.ok) {
        console.log(response);
        return false;
    };
    
    let result = await response.json();
    return result.barcode_path;
} 

// http://192.168.0.218:8000/products/1226269053/barcode?barcode=file:///C:/Users/Meriodas/Downloads/HTTP%C2%A0%E2%80%94%20%D1%8D%D1%82%D0%BE%20%D0%B3%D0%B8%D0%BF%D0%B5%D1%80%D1%82%D0%B5%D0%BA%D1%81%D1%82%D0%BE%D0%B2%D1%8B%D0%B9%20%D0%BF%D1%80%D0%BE%D1%82%D0%BE%D0%BA%D0%BE%D0%BB%20%D0%BF%D0%B5%D1%80%D0%B5%D0%B4%D0%B0%D1%87%D0%B8%20%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%20%D0%BF%D1%80%D0%B8%D0%BA%D0%BB%D0%B0%D0%B4%D0%BD%D0%BE.pdf