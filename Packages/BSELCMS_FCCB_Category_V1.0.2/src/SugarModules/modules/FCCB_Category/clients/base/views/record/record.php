<?php

$viewdefs['FCCB_Category']['base']['view']['record'] = [
    'buttons' => [
        ['type' => 'button', 'name' => 'cancel_button', 'label' => 'LBL_CANCEL_BUTTON_LABEL', 'css_class' => 'btn-invisible btn-link', 'showOn' => 'edit'],
        ['type' => 'rowaction', 'event' => 'button:save_button:click', 'name' => 'save_button', 'label' => 'LBL_SAVE_BUTTON_LABEL', 'css_class' => 'btn btn-primary', 'showOn' => 'edit', 'acl_action' => 'edit'],
        ['type' => 'actiondropdown', 'name' => 'main_dropdown', 'primary' => true, 'showOn' => 'view', 'buttons' => [
            ['type' => 'rowaction', 'event' => 'button:edit_button:click', 'name' => 'edit_button', 'label' => 'LBL_EDIT_BUTTON_LABEL', 'acl_action' => 'edit'],
        ]],
    ],
    'panels' => [
        ['name' => 'panel_header', 'header' => true, 'fields' => [['name' => 'picture', 'type' => 'avatar', 'size' => 'large', 'readonly' => true], 'name']],
        ['name' => 'panel_body', 'label' => 'LBL_RECORD_BODY', 'columns' => 2, 'labelsOnTop' => true, 'fields' => ['description', 'assigned_user_name', 'team_name']],
    ],
];
