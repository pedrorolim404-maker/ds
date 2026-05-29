aliancaRebelde = ["Luke Skywalker", "Leia Organa", "Han solo"];
console.log("Esquadrão inicial:", aliancaRebelde);
console.log(aliancaRebelde[1])

aliancaRebelde.push("Chewbacca");
console.log("Reforços chegaram:", aliancaRebelde);

aliancaRebelde.unshift("Lando calrissian");
console.log("Um velho amigo se juntou á causa:", aliancaRebelde)
console.log(aliancaRebelde[0])

aliancaRebelde.pop();
console.log("Chewie foi  consertar a Falcon...", aliancaRebelde)

aliancaRebelde.shift();
console.log("Lando foi cuidar de Bespin...", aliancaRebelde)

const milenniumFalcon = {
    nome: "Milennium Falcon",
    piloto: "Han Solo",
    "ano de fabricação": 60
};
console.log(milenniumFalcon)

milenniumFalcon.copiloto = "Chewbacca"

console.log("Ano:", milenniumFalcon['ano de fabricação']);

const temHyperdrive = 'hyperdrive' in milenniumFalcon;
console.log(`A nave possui um hyperdrive? ${temHyperdrive}`)

const droids = [
    {nome: "R2-D2", funcao: "Astromecanico" },
    {nome: "C-3PO", funcao: "Protocolo" },
]

droids[0].funcao = "Heroi da Aliança";
console.log("Função do R2-D2 atualizada:", droids[0]);