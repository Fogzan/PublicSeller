import {url} from "./url.js"

export let getAllSupplies = async function() {
    // console.log(123);
    let response = await fetch(url + "/supplies/");

    if (!response.ok) {
        console.log(response);
        return null
    }

    let result = await response.json();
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
