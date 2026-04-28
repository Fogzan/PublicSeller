import {url} from "./url.js"

export let addCount = async function(idItem, count) {
    let response = await fetch(url + `/warehouse/${idItem}/add-quantity/`, {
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