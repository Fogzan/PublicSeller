import {url} from "./url.js"

export let getReservedFBS = async function(shop) {
    console.log("loading fbs:" + shop);
    let response = await fetch(url + `/reserved-fbs/${shop}/`);

    if (!response.ok) {
        console.log(response);
        return "No products found for this shop"
    }

    let result = await response.json();
    console.log(result);
    return result;
}