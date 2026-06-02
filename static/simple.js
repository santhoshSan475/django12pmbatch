
async  function getData(){
   let url = 'http://127.0.0.1:8000/api/v5/product/'
   try{
      let response = await fetch(url);
      let data = await response.json()
      let tbody = document.getElementsByTagName("tbody")[0]
      data.results.forEach((value)=>{
         let tr = document.createElement("tr")
         tr.innerHTML = `
             <td>${value.id}</td>
             <td>${value.productName}</td>
             <td>${value.price}</td>
             <td>${value.quantity}</td>
             <td>${value.color}</td>
         `
         tbody.appendChild(tr)
      })
   }
   catch(err){
     console.error(err)
   }
}

getData()



