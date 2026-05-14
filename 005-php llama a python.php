<?php
chdir(__DIR__); // ensure same folder as this PHP file

$output = [];
$return_var = 0;

// Ejecuta la utilidad PDF principal y muestra la información del documento
exec("python3 pdf_tool.py info BOE-A-2023-13221.pdf 2>&1", $output, $return_var);
echo '<p>Resultado desde Python:</p><br>';
echo "<pre>";
foreach ($output as $line) {
    echo htmlspecialchars($line) . "\n";
}
echo "</pre>";

echo "Return code: $return_var";
?>
