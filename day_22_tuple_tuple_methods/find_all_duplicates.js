

var text="hello world"



var textCount={}

Array.from(text).forEach(ch=>ch in textCount? textCount[ch]+=1:textCount[ch]=1)

for(let [k,v] of Object.entries(textCount)){
    if(v==1){
        console.log(k);
        
    }
}

