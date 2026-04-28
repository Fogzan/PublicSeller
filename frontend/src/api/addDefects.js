import {url} from "./url.js"

export let addDefects = async function(idItem, count) {
    let response = await fetch(url + `/warehouse/${idItem}/add-defective/`, {
        method: "POST",
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({"amount": count})
    })

    if (!response.ok) {
        console.log(response);
        return null;
    };
    
    let result = await response.json();
    return result
} 