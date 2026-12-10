/**
 * Tablero interactivo de la ejecución del Presupuesto Anual de Bogotá, cierre 2025.
 *
 * Web app de Google Apps Script. Los datos van embebidos en Data.html, que genera
 * scripts/build_data.py a partir del Excel de la SDH ya validado. Los filtros y las
 * agregaciones se calculan en el navegador (App.html), así que el tablero no hace
 * llamadas al servidor después de cargar.
 *
 * Con acceso a BigQuery, getData() podría consultar en tiempo real una tabla de
 * ejecución actualizada (servicio avanzado BigQuery) en lugar de leer los datos
 * embebidos. Ver README, sección "Evolución: datos en tiempo real con BigQuery".
 */

/** Punto de entrada del web app. */
function doGet() {
  return HtmlService.createTemplateFromFile('index')
    .evaluate()
    .setTitle('Ejecución presupuestal Bogotá 2025')
    .addMetaTag('viewport', 'width=device-width, initial-scale=1')
    .setXFrameOptionsMode(HtmlService.XFrameOptionsMode.ALLOWALL);
}

/** Inserta el contenido de otro archivo HTML del proyecto (estilos, script, datos). */
function include(filename) {
  return HtmlService.createHtmlOutputFromFile(filename).getContent();
}
