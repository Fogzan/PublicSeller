import {url} from "./url.js"

export let addWorkpieces = async function(idItem, count) {
    let response = await fetch(url + `/warehouse/${idItem}/add-blanks/`, {
        method: "POST",
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({"amount": count})
    })

    if (!response.ok) {
        return null;
    };
    
    let result = await response.json();
    return result
} 