const titulo = document.getElementById('titulo');
titulo.innerText = 'Você esta na Matrix.';
 
titulo.style.color = '#fff'
 
const areaAgentes = document.getElementById('agentes');
 
const dadosAgentes = [
    { nome: 'Agente Smith', foto: 'https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQt_YiegUtBP-pNu_ULlv-m5x7gwtTR3CHVhQ&s' },
    { nome: 'Agente Jones', foto: 'https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRoBEjNUGb12QKrswieqFyFzOnoXl8eG1C88A&s'}
];
 
dadosAgentes.forEach(agente => {
    const novoCard = document.createElement('div');
    novoCard.className = 'card';
    novoCard.innerHTML = `<img src= "${agente.foto} alt= "${agente.nome}">
    <p>${agente.nome}</p>`;
 
    areaAgentes.appendChild(novoCard);
 
});

titulo.innerText = 'Olá, Neo';

const body = document.querySelector('body');
body.style.backgroundColor = '#0a0a0a';

const p = document.createElement('p');
p.innerHTML = `<p>`
``