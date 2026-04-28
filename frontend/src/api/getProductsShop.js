import {url} from "./url.js"

export let getProductsShop = async function(shop) {
    console.log("loading shop:" + shop);
    let response = await fetch(url + `/products/${shop}/`);

    if (!response.ok) {
        console.log(response);
        return null
    }

    let result = await response.json();
    console.log(result);
    return result;
}