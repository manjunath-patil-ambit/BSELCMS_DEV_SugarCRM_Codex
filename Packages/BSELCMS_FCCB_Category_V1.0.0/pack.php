#!/usr/bin/env php
<?php

declare(strict_types=1);

$packageId = 'BSE_FCCB_Category';
$packageLabel = 'BSE_FCCB_Category';
$packageDescription = 'Base SugarCRM module FCCB Category.';
$targetVersion = '25.1.3';
$allowedFlavors = ['PRO', 'ENT', 'ULT'];
$version = $argv[1] ?? (is_file(__DIR__ . '/version') ? trim((string) file_get_contents(__DIR__ . '/version')) : '');

if (preg_match('/^\d+\.\d+\.\d+$/', $version) !== 1) {
    fwrite(STDERR, "A semantic package version is required (for example 1.0.0).\n");
    exit(2);
}

$sourceRoot = __DIR__ . '/src';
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

$installdefs = ['id' => $packageId, 'beans' => [], 'copy' => [], 'language' => [], 'sidecar' => [], 'layoutdefs' => []];
$iterator = new RecursiveIteratorIterator(new RecursiveDirectoryIterator($sourceRoot, FilesystemIterator::SKIP_DOTS));
$files = [];
foreach ($iterator as $file) {
    if ($file->isFile()) {
        $files[] = $file->getPathname();
    }
}
sort($files, SORT_STRING);

foreach ($files as $filePath) {
    $relative = str_replace('\\', '/', substr($filePath, strlen($sourceRoot) + 1));
    $archivePath = 'src/' . $relative;
    if (preg_match('#^SugarModules/modules/FCCB_Category/FCCB_Category\.php$#', $relative) === 1) {
        $installdefs['beans'][] = ['module' => 'FCCB_Category', 'class' => 'FCCB_Category', 'path' => $archivePath, 'tab' => true];
        $installdefs['copy'][] = ['from' => '<basepath>/' . $archivePath, 'to' => 'modules/FCCB_Category/FCCB_Category.php'];
    } elseif (preg_match('#^SugarModules/modules/FCCB_Category/clients/base/layouts/subpanels/(.+\.php)$#', $relative) === 1) {
        $installdefs['sidecar'][] = ['from' => '<basepath>/' . $archivePath, 'to_module' => 'FCCB_Category'];
    } elseif (preg_match('#^SugarModules/modules/FCCB_Category/metadata/subpaneldefs\.php$#', $relative) === 1) {
        $installdefs['layoutdefs'][] = ['from' => '<basepath>/' . $archivePath, 'to_module' => 'FCCB_Category'];
    } elseif (preg_match('#^SugarModules/modules/FCCB_Category/language/(.+)\.lang\.php$#', $relative, $matches) === 1) {
        $installdefs['language'][] = ['from' => '<basepath>/' . $archivePath, 'to_module' => 'FCCB_Category', 'language' => $matches[1]];
    } elseif (preg_match('#^SugarModules/language/application/(.+)\.lang\.php$#', $relative, $matches) === 1) {
        $installdefs['language'][] = ['from' => '<basepath>/' . $archivePath, 'to_module' => 'application', 'language' => $matches[1]];
    } else {
        $destination = preg_replace('#^SugarModules/modules/FCCB_Category/#', 'modules/FCCB_Category/', $relative);
        $installdefs['copy'][] = ['from' => '<basepath>/' . $archivePath, 'to' => $destination];
    }
}

$zip = new ZipArchive();
if ($zip->open($zipPath, ZipArchive::CREATE | ZipArchive::EXCL) !== true) {
    fwrite(STDERR, "Could not create release ZIP.\n");
    exit(1);
}
foreach ($files as $filePath) {
    $relative = str_replace('\\', '/', substr($filePath, strlen($sourceRoot) + 1));
    $zip->addFile($filePath, 'src/' . $relative);
}
$zip->addFromString('manifest.php', "<?php\n\$manifest = " . var_export($manifest, true) . ";\n\$installdefs = " . var_export($installdefs, true) . ";\n");
$zip->close();
fwrite(STDOUT, "Created {$zipPath}\n");

