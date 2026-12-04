<?php

class FCCB_Category extends SugarBean
{
    public $object_name = 'FCCB_Category';
    public $table_name = 'fccb_categories';
    public $module_dir = 'FCCB_Category';
    public $module_name = 'FCCB_Category';
    public $importable = true;

    public $name;
    public $description;
    public $assigned_user_id;
    public $assigned_user_name;
    public $team_id;
    public $team_name;
}

