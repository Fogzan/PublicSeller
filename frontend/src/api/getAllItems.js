import {url} from "./url.js"

export let getAllItems = async function() {
    let response = await fetch(url + "/warehouse/");

    if (!response.ok) {
        console.log(response);
        return null
    }

    let result = await response.json();
    return result;
}

