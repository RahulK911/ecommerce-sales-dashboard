const baseURL = "http://127.0.0.1:5000"


// ---------------- KPI ----------------

fetch(`${baseURL}/api/kpis`)

.then(response => response.json())

.then(data => {

document.getElementById("sales").innerText =
data.total_sales

document.getElementById("orders").innerText =
data.total_orders

document.getElementById("avg").innerText =
data.avg_order_value

})



// ---------------- Sales Chart ----------------

fetch(`${baseURL}/api/sales_by_month`)

.then(response => response.json())

.then(data => {

const labels =
data.map(item => item.month)

const values =
data.map(item => item.total_price)


new Chart(

document.getElementById("salesChart"),

{

type: "line",

data: {

labels: labels,

datasets: [{

label: "Sales",

data: values

}]

}

})

})




// ---------------- Top Products Chart ----------------

fetch(`${baseURL}/api/top_products`)

.then(response => response.json())

.then(data => {

const labels =
data.map(item => item.product_name)

const values =
data.map(item => item.total_price)


new Chart(

document.getElementById("productChart"),

{

type: "bar",

data: {

labels: labels,

datasets: [{

label: "Top Products",

data: values

}]

}

})

})




// ---------------- Report Download ----------------

function downloadReport(){

const start =
document.getElementById("start").value

const end =
document.getElementById("end").value


window.open(

`${baseURL}/api/generate_report?start_date=${start}&end_date=${end}`

)

}

function downloadCSV(){

const start =
document.getElementById("start").value

const end =
document.getElementById("end").value


window.open(

`${baseURL}/api/generate_csv?start_date=${start}&end_date=${end}`

)

}