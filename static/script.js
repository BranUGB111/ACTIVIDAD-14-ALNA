async function enviarMensaje() {

    let mensaje =
        document.getElementById("mensaje").value;

    if(mensaje.trim()===""){
        return;
    }

    let chat =
        document.getElementById("chat");

    chat.innerHTML +=
        `<p><strong>Tú:</strong> ${mensaje}</p>`;

    let respuesta =
        await fetch("/mensaje",{
            method:"POST",
            headers:{
                "Content-Type":"application/json"
            },
            body:JSON.stringify({
                mensaje:mensaje
            })
        });

    let datos =
        await respuesta.json();

    chat.innerHTML +=
        `<p><strong>Bot:</strong> ${datos.respuesta}</p>`;

    document.getElementById("mensaje").value="";

    chat.scrollTop =
        chat.scrollHeight;
}