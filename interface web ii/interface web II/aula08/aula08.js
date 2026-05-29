const mensagem = document.getElementById('mensagem-joyce')

mensagem.innerText = 'ESTOU AQUI';

mensagem.style.color = '#eab308'

const laboratorio = document.querySelector('#laboratorio-hawkins')
laboratorio.style.backgroundColor = 'rgba(20, 0, 0, 0.5)';

const membrosClube = document.querySelectorAll('.membro')

membrosClube.forEach((membro) => {
    membro.innerText += ' (Presente)';
    membro.style.color = '#818cf8';
});

console.log(membrosClube)

const titulo = document.getElementById('titulo')
titulo.innerText = 'Portal Aberto'

const membro = document.getElementsByClassName('.membro')
membro.length
console.log(membro)

const monstro = laboratorio.querySelector('.monstro')
alert(monstro.textContent)
console.log(monstro.textContent)

console.log(laboratorio)
console.log(monstro)

const meb = document.document.querySelectorAll('.membro')
meb.forEach