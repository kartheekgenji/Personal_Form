document.addEventListener('DOMContentLoaded', function() {
    const pincodeInput = document.getElementById('id_pincode');
    const villageInput = document.getElementById('id_village');
    const districtInput = document.getElementById('id_district');
    const stateInput = document.getElementById('id_state');
    const countryInput = document.getElementById('id_country');

    if (pincodeInput) {
        pincodeInput.addEventListener('blur', function() {
            const pincode = pincodeInput.value;
            if(pincode.length === 6){
                fetch(`https://api.postalpincode.in/pincode/${pincode}`)
                .then(response => response.json())
                .then(data => {
                    if(data[0].PostOffice){
                        const post = data[0].PostOffice[0];
                        villageInput.value = post.Name;
                        districtInput.value = post.District;
                        stateInput.value = post.State;
                        countryInput.value = post.Country;
                    } else {
                        villageInput.value = "";
                        districtInput.value = "";
                        stateInput.value = "";
                        countryInput.value = "";
                    }
                })
                .catch(err => console.log(err));
            }
        });
    }
});
