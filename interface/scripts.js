document.getElementById("creditForm").addEventListener("submit", async function(e) {
  e.preventDefault(); // Empêche la soumission normale du formulaire
  
  console.log("Form submitted"); // Debug

  // Afficher le loading
  const loadingDiv = document.getElementById("loading");
  const resultDiv = document.getElementById("result");
  loadingDiv.classList.remove("d-none");
  resultDiv.classList.add("d-none");

  const formData = new FormData(this);
  const data = Object.fromEntries(formData.entries());
  
  console.log("Form data:", data); // Debug

  // Mapping des noms de champs simplifiés vers les noms attendus par l'API
  const processedData = {
    age_cat: data['age_cat'],
    emprunteur_salaire: parseFloat(data['emprunteur_salaire']) || 0,
    coemprunteur_salaire: parseFloat(data['coemprunteur_salaire']) || 0,
    cumul_crd_conso: parseFloat(data['cumul_crd_conso']) || 0,
    nbr_credit_conso: parseFloat(data['nbr_credit_conso']) || 0,
    cumul_crd_immo: parseFloat(data['cumul_crd_immo']) || 0,
    nbr_credit_immo: parseFloat(data['nbr_credit_immo']) || 0,
    nbr_enfants: parseFloat(data['nbr_enfants']) || 0,
    'emprunteur.situation_familiale.libelle': data['emprunteur_situation_familiale'] || '',
    'emprunteur.anciennete': parseFloat(data['emprunteur_anciennete']) || 0,
    'emprunteur.dette_divers.retard_loyer': parseFloat(data['emprunteur_dette_retard_loyer']) || 0,
    'emprunteur.dette_divers.retard_impot': parseFloat(data['emprunteur_dette_retard_impot']) || 0,
    'emprunteur.dette_divers.decouvert': parseFloat(data['emprunteur_dette_decouvert']) || 0,
    'emprunteur.charge.loyer': parseFloat(data['emprunteur_charge_loyer']) || 0,
    'emprunteur.charge.charge_courante': parseFloat(data['emprunteur_charge_courante']) || 0,
    'emprunteur.complement.tresorerie': parseFloat(data['emprunteur_tresorerie']) || 0,
    'emprunteur.nombre_rejets': parseFloat(data['emprunteur_nombre_rejets']) || 0,
    'emprunteur.estimation_retraite': parseFloat(data['emprunteur_estimation_retraite']) || 0,
    'coemprunteur.situation_familiale.libelle': data['coemprunteur_situation_familiale'] || '',
    'coemprunteur.anciennete': parseFloat(data['coemprunteur_anciennete']) || 0,
    'type_dossier': data['type_dossier'] || '',
    'type_contrat_menage': data['type_contrat_menage'] || ''
  };

  console.log("Processed data for API:", processedData); // Debug

  try {
    const response = await fetch("http://127.0.0.1:5000/predict", {
      method: "POST",
      headers: { 
        "Content-Type": "application/json",
        "Accept": "application/json"
      },
      body: JSON.stringify(processedData),
    });

    console.log("Response status:", response.status); // Debug

    if (!response.ok) {
      throw new Error(`HTTP error! status: ${response.status}`);
    }

    const result = await response.json();
    console.log("API result:", result); // Debug

    // Cacher le loading et afficher le résultat
    loadingDiv.classList.add("d-none");
    resultDiv.classList.remove("d-none");
    
    if (result.error) {
      resultDiv.className = "alert alert-danger mt-4";
      resultDiv.textContent = `Erreur : ${result.error}`;
    } else {
      resultDiv.className = `alert mt-4 ${result.prediction ? "alert-success" : "alert-danger"}`;
      resultDiv.innerHTML = `
        <h5 class="alert-heading">${result.message}</h5>
        <hr>
        <p class="mb-1"><strong>Probabilité :</strong> ${result.probability}</p>
        <p class="mb-0"><strong>Statut :</strong> ${result.prediction === 1 ? 'Solvable' : 'Non solvable'}</p>
      `;
    }
  } catch (error) {
    console.error("Error:", error); // Debug
    loadingDiv.classList.add("d-none");
    resultDiv.classList.remove("d-none");
    resultDiv.className = "alert alert-danger mt-4";
    resultDiv.innerHTML = `
      <h5 class="alert-heading">Erreur de connexion</h5>
      <hr>
      <p class="mb-0">Impossible de se connecter à l'API. Vérifiez que le serveur Flask est démarré.</p>
      <small>Détails : ${error.message}</small>
    `;
  }
});

// Debug: Vérifier que le script est chargé
console.log("JavaScript loaded successfully");

// Optionnel: Ajouter des valeurs par défaut pour le test
document.addEventListener('DOMContentLoaded', function() {
  // Vous pouvez pré-remplir certains champs pour les tests
  console.log("DOM fully loaded");
});