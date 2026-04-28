import {url} from "./url.js"

export let minusBlankSupply = async function(idSupplyItem, count) {
    let response = await fetch(url + `/supplies/products/${idSupplyItem}/remove-ready-quantity/`, {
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