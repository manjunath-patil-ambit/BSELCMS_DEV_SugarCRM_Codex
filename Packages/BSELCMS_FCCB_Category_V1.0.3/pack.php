#!/usr/bin/env php
<?php

declare(strict_types=1);

$packageId = 'BSE_FCCB_Category';
$packageLabel = 'BSE_FCCB_Category';
$packageDescription = 'Base SugarCRM module FCCB Category.';
$targetVersion = '25.1.3';
$allowedFlavors = ['PRO', 'ENT', 'ULT'];
$moduleName = 'FCCB_Category';
$moduleArchiveDir = 'SugarModules/modules/' . $moduleName;
$beanClass = 'FCCB_Category';
$beanInstallPath = 'modules/' . $moduleName . '/' . $beanClass . '.php';
$version = $argv[1] ?? (is_file(__DIR__ . '/version') ? trim((string) file_get_contents(__DIR__ . '/version')) : '');

if (preg_match('/^\d+\.\d+\.\d+$/', $version) !== 1) {
    fwrite(STDERR, "A semantic package version is required (for example 1.0.0).\n");
    exit(2);
}

$sourceRoot = __DIR__ . '/src';
$iconRoot = __DIR__ . '/icons';
$releaseDir = __DIR__ . '/releases';
if (!is_dir($sourceRoot) || !is_dir($releaseDir) && !mkdir($releaseDir, 0775, true) && !is_dir($releaseDir)) {
    fwrite(STDERR, "Package source or releases directory is unavailable.\n");
    exit(2);
}

$zipPath = $releaseDir . '/BSELCMS_FCCB_Category_V' . $version . '.zip';
if (file_exists($zipPath)) {
    fwrite(STDERR, "Refusing to overwrite existing release: {$zipPath}\n");
    exit(2);
}

$beanSourcePath = $moduleArchiveDir . '/' . $beanClass . '.php';
if (!is_file($sourceRoot . '/' . $beanSourcePath)) {
    fwrite(STDERR, "Expected bean source is missing: {$beanSourcePath}\n");
    exit(2);
}

$manifest = [
    'key' => 'BSE',
    'name' => $packageLabel,
    'description' => $packageDescription,
    'built_in_version' => $targetVersion,
    'version' => $version,
    'acceptable_sugar_versions' => ['exact_matches' => [$targetVersion]],
    'acceptable_sugar_flavors' => $allowedFlavors,
    'author' => 'Ambit Software',
    'readme' => '',
    'icon' => '',
    'is_uninstallable' => true,
    'published_date' => gmdate('Y-m-d H:i:s'),
    'remove_tables' => 'prompt',
    'type' => 'module',
];

$installdefs = [
    'id' => $packageId,
    'beans' => [[
        'module' => $moduleName,
        'class' => $beanClass,
        'path' => $beanInstallPath,
        'tab' => true,
    ]],
    'layoutdefs' => [],
    'relationships' => [],
    'copy' => [[
        'from' => '<basepath>/' . $moduleArchiveDir,
        'to' => 'modules/' . $moduleName,
    ]],
    'language' => [[
        'from' => '<basepath>/SugarModules/language/application/en_us.lang.php',
        'to_module' => 'application',
        'language' => 'en_us',
    ]],
    'image_dir' => '<basepath>/icons',
];

$iterator = new RecursiveIteratorIterator(new RecursiveDirectoryIterator($sourceRoot, FilesystemIterator::SKIP_DOTS));
$files = [];
foreach ($iterator as $file) {
    if ($file->isFile()) {
        $files[] = $file->getPathname();
    }
}
$iconFiles = [];
if (is_dir($iconRoot)) {
    $iconIterator = new RecursiveIteratorIterator(new RecursiveDirectoryIterator($iconRoot, FilesystemIterator::SKIP_DOTS));
    foreach ($iconIterator as $file) {
        if ($file->isFile()) {
            $iconFiles[] = $file->getPathname();
        }
    }
}
sort($files, SORT_STRING);
sort($iconFiles, SORT_STRING);

$zip = new ZipArchive();
if ($zip->open($zipPath, ZipArchive::CREATE | ZipArchive::EXCL) !== true) {
    fwrite(STDERR, "Could not create release ZIP.\n");
    exit(1);
}
foreach ($files as $filePath) {
    $relative = str_replace('\\', '/', substr($filePath, strlen($sourceRoot) + 1));
    $zip->addFile($filePath, $relative);
}
foreach ($iconFiles as $filePath) {
    $relative = str_replace('\\', '/', substr($filePath, strlen(__DIR__) + 1));
    $zip->addFile($filePath, $relative);
}
$zip->addFromString('manifest.php', "<?php\n\$manifest = " . var_export($manifest, true) . ";\n\$installdefs = " . var_export($installdefs, true) . ";\n");
$zip->close();
fwrite(STDOUT, "Created {$zipPath}\n");
