document.addEventListener('DOMContentLoaded', function() {

    const evento = {
        titulo: "Evento Estudiantil",
        fecha: "2025-10-30T13:00:00-03:00",
        lugar: "Patio Interior",
        textobtn: "Ver Eventos",
        btnlog: "Iniciar Sesion",
        btnreg: "Crear Cuenta",
        btnlogout: "Cerrar Sesion"
    }

    document.getElementById("titulo").textContent = evento.titulo;

    const btn = document.getElementById("btn");
    if(btn){
        btn.textContent = evento.textobtn;
    }

    const btnlog = document.getElementById("btnlog");
    if(btnlog){
        btnlog.textContent = evento.btnlog;
    }

    const btnlogout = document.getElementById("btnlogout");
    if(btnlogout){
        btnlogout.textContent = evento.btnlogout;
    }

    const btnreg = document.getElementById("btnreg");
    if(btnreg){
        btnreg.textContent = evento.btnreg;
    }
    

    const info = document.getElementById("informacion");
    if(info){ 
        info.innerHTML =
        "La USM (sede Viña del Mar)<br>¡Esta preparando un gran evento estudiantil!"
        + "<br>Donde habran Charlas, Talleres, Ferias, Conciertos y mucho mas."
        +"<br>Todo esto en su " + evento.lugar + " el dia Miercoles 10 de Septiembre a las 13 horas";
    }

    dayjs.extend(dayjs_plugin_utc);
    dayjs.extend(dayjs_plugin_timezone);
    dayjs.extend(dayjs_plugin_duration);


    function iniciarCuenta(){
        const cuenta = document.getElementById("cuentaAtras");
        if(!cuenta){
            return;
        }

        const esperada = dayjs(evento.fecha);

        function iniciar(){
            const actual = dayjs();
            let diff = esperada.diff(actual)

            if(diff<=0){
                cuenta.textContent = "El evento ha comenzado"
                return;
            }

            const dur =dayjs.duration(diff);
            const hora = Math.floor(dur.asHours());
            const minuto = dur.minutes();
            const segundo = dur.seconds();

            cuenta.textContent = `${hora} Horas con ${minuto} Minutos y ${segundo} Segundos restantes...`

        }
        iniciar();
        setInterval(iniciar, 1000);
    }

    iniciarCuenta();

});