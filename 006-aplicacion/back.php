<?php
declare(strict_types=1);

$uploadDir = __DIR__ . '/uploads/';

if (!is_dir($uploadDir)) {
    mkdir($uploadDir, 0775, true);
}

function h(string $value): string {
    return htmlspecialchars($value, ENT_QUOTES | ENT_SUBSTITUTE, 'UTF-8');
}

function getPythonBinary(): string {
    $candidates = [
        __DIR__ . '/../venv/bin/python',
        __DIR__ . '/../venv/Scripts/python.exe',
        'python3',
        'python'
    ];

    foreach ($candidates as $candidate) {
        $command = escapeshellcmd($candidate) . ' --version 2>&1';
        $output = shell_exec($command);
        if ($output !== null && stripos($output, 'python') !== false) {
            return $candidate;
        }
    }

    return 'python';
}

$message = '';
$success = false;
$outputLog = '';

if ($_SERVER['REQUEST_METHOD'] !== 'POST') {
    $message = 'Acceso no válido.';
} elseif (!isset($_FILES['pdf_file'])) {
    $message = 'No se recibió ningún archivo.';
} else {
    $file = $_FILES['pdf_file'];

    if (($file['error'] ?? UPLOAD_ERR_NO_FILE) !== UPLOAD_ERR_OK) {
        $message = 'Hubo un error al subir el archivo.';
    } else {
        $originalName = $file['name'] ?? 'archivo.pdf';
        $tmpName = $file['tmp_name'] ?? '';
        $extension = strtolower(pathinfo($originalName, PATHINFO_EXTENSION));

        $finfo = finfo_open(FILEINFO_MIME_TYPE);
        $mimeType = $finfo ? finfo_file($finfo, $tmpName) : '';
        if ($finfo) {
            finfo_close($finfo);
        }

        if ($extension !== 'pdf') {
            $message = 'El archivo debe tener extensión .pdf.';
        } elseif ($mimeType !== 'application/pdf') {
            $message = 'El archivo subido no parece ser un PDF válido.';
        } else {
            $safeBaseName = preg_replace('/[^a-zA-Z0-9_-]/', '_', pathinfo($originalName, PATHINFO_FILENAME));
            if ($safeBaseName === '') {
                $safeBaseName = 'documento';
            }

            $token = time() . '_' . bin2hex(random_bytes(4));
            $finalName = $safeBaseName . '_' . $token . '.pdf';
            $destination = $uploadDir . $finalName;

            if (!move_uploaded_file($tmpName, $destination)) {
                $message = 'No se pudo guardar el archivo en el servidor.';
            } else {
                $outputDir = __DIR__ . '/../paginas/' . $safeBaseName . '_' . $token;
                $pythonBin = getPythonBinary();
                $scriptPath = realpath(__DIR__ . '/../pdf_tool.py');
                $cmd = escapeshellcmd($pythonBin) . ' ' . escapeshellarg($scriptPath)
                    . ' split ' . escapeshellarg($destination)
                    . ' --output-dir ' . escapeshellarg($outputDir)
                    . ' --prefix ' . escapeshellarg($safeBaseName)
                    . ' 2>&1';

                $outputLog = shell_exec($cmd);
                if ($outputLog !== null) {
                    $success = true;
                    $message = 'Archivo procesado correctamente.';
                } else {
                    $message = 'Error al ejecutar la herramienta de procesamiento de PDF.';
                }
            }
        }
    }
}
?>
<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>me_gustan_los_pdf - Resultado</title>
  <link rel="stylesheet" href="styles.css">
</head>
<body>
  <header class="topbar">
    <div class="brand">
      <div class="brand-mark">pdf</div>
      <div class="brand-text">
        <h1>me_gustan_los_pdf</h1>
        <p>Resultado del procesamiento</p>
      </div>
    </div>
  </header>

  <main class="container">
    <section class="intro">
      <h2>Resultado</h2>
      <p>Estado del procesamiento del PDF.</p>
    </section>

    <section class="result-panel">
      <div class="result-box <?php echo $success ? 'result-success' : 'result-error'; ?>">
        <p><?php echo h($message); ?></p>
      </div>

      <?php if ($success && $outputLog !== ''): ?>
        <section class="log-panel">
          <h3>Registro de ejecución</h3>
          <pre><?php echo h($outputLog); ?></pre>
        </section>
      <?php endif; ?>

      <div class="form-actions">
        <a href="action.html" class="button-primary">Procesar otro PDF</a>
        <a href="index.html" class="button-secondary">Volver al inicio</a>
      </div>
    </section>
  </main>
</body>
</html>
