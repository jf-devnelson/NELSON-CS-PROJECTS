// Hide all answers when page loads
$(".answer").hide();

// Expand or collapse answer
$(".question").click(function(){

$(this).next(".answer").slideToggle();

});

// Search FAQ
$("#searchBox").keyup(function(){

let search=$(this).val().toLowerCase();

let found=false;

$(".faq").each(function(){

let question=$(this).find(".question").text().toLowerCase();

if(question.indexOf(search)>-1){

$(this).show();

found=true;

}

else{

$(this).hide();

}

});

if(found){

$("#noResult").hide();

}

else{

$("#noResult").show();

}

});