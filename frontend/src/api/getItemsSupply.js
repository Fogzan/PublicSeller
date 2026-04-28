import {url} from "./url.js"

export let getItemsSupply = async function(idSupply) {
    let response = await fetch(url + `/supplies/${idSupply}/products/`);

    if (!response.ok) {
        console.log(response);
        return null
    }

    let result = await response.json();
    // console.log(result);
    return result;
}





// export let authorization = async function(user) {
//     let response = await fetch(url + "/test-user", {
//         method: "POST",
//         headers: {
//             'Content-Type': 'application/json'
//         },
//         body: JSON.stringify(user)
//     })
//     let result = await response.json();
