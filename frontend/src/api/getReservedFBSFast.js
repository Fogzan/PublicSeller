import {url} from "./url.js"

export let getReservedFBSFast = async function(shop) {
    console.log("fast loading fbs:" + shop);
    let response = await fetch(url + `/reserved-fbs-fast/${shop}/`);

    if (!response.ok) {
        console.log(response);
        return null
    }

    let result = await response.json();
    console.log(result);
    return result;
}