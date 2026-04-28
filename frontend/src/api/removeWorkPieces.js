import {url} from "./url.js"

export let removeWorkPieces = async function(idItem) {
    let response = await fetch(url + `/warehouse/${idItem}/zeroing-blanks/`, {
        method: "POST",
    })

    if (!response.ok) {
        console.log(response);
        return null;
    };
    
    let result = await response.json();
    return result
} 