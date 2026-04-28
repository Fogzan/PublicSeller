import {url} from "./url.js"

export let getProductsShopFast = async function(shop) {
    console.log("fast loading shop:" + shop);
    let response = await fetch(url + `/products-fast/${shop}/`);

    if (!response.ok) {
        console.log(response);
        return null
    }

    let result = await response.json();
    console.log(result);
    return result;
}