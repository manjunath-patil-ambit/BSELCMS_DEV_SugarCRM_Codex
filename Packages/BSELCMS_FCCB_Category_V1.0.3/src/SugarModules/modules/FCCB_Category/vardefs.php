<?php

$dictionary['FCCB_Category'] = [
    'table' => 'fccb_categories',
    'audited' => true,
    'activity_enabled' => false,
    'duplicate_merge' => true,
    'unified_search' => true,
    'full_text_search' => true,
    'unified_search_default_enabled' => true,
    'fields' => [],
    'relationships' => [],
    'indices' => [],
    'optimistic_locking' => true,
];

VardefManager::createVardef('FCCB_Category', 'FCCB_Category', ['basic', 'team_security', 'assignable', 'taggable']);
