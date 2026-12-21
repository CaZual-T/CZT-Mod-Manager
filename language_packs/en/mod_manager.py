# Mod Manager Tab - English strings

# === Button Tooltips ===
TIP_SELECT_ALL          = "Select all mods"
TIP_TOGGLE_ALL          = "Enable/Disable all mods"
TIP_QUICK_SAVE          = "Save enabled mods as a loadout"
TIP_RESTORE_BACKUP      = "Create and manage backups"
TIP_SCAN_UPDATES        = "Check all mods for updates"
TIP_BROWSE_NEXUS        = "Browse Nexus Mods for this game"
TIP_DOWNLOAD_SELECTED   = "Download selected mods (Shift+D)"
TIP_DISABLE             = "Disable selected mods"
TIP_RESTORE_DISABLED    = "Restore disabled mods"
TIP_DELETE              = "Delete selected mods"
TIP_CREATE_BACKUP       = "Create backup of mods and/or mods_list.json."
TIP_HIDE_DISABLED       = "Hide disabled mods from the list/grid"
TIP_VIEW_LIST           = "List view"
TIP_VIEW_GRID           = "Grid view"

# === Main Tab Labels ===
TAB_TITLE_MANAGE_MODS   = "Manage Mods"
LBL_HIDE_DISABLED       = "Hide Disabled"

# === Loadouts Dropdown ===
BTN_LOADOUTS = "Loadouts"
TIP_LOADOUTS = (
	"1.) Start by disabling all of your mods, then enable the mods you want for the new loadout.\n"
	"2.) Click the save icon to save enabled mods as a loadout file.\n"
	" - Saved loadouts can be switched from this dropdown at any time.\n"
	" - In Manage All, each loadout row has rename, copy-file, and download icons.\n"
	" - Use 'Import from file' to add loadouts from another JSON file.\n"
	" - You can also delete/edit loadout info by clicking 'Manage All'."
)
LBL_LOADOUTS_HEADER_SAVED = "Saved Loadouts"
LBL_LOADOUTS_EMPTY = "No loadouts"
LBL_LOADOUTS_HEADER_MANAGE = "Manage"
BTN_LOADOUT_MANAGER = "Loadout Manager"
LBL_LOADOUTS_HEADER_QUICK_ACTIONS = "Quick Actions"
BTN_IMPORT_LOADOUT_FILE = "Import Loadout File"
BTN_IMPORT_DOWNLOAD_LOADOUT = "Import + Download Loadout"

# === Search Bar ===
SEARCH_PLACEHOLDER = "Search mods : {profile}"

# === Sort / Filter ===
TIP_SORT_BY_MOD_NAME    = "Sort by Mod Name"
TIP_SORT_BY_CREATOR     = "Sort by Creator"
BTN_SORT_FILTER         = "Sort/Filter"

SORT_SECTION_DISPLAY_NAME   = "Display Name"
SORT_AZ_DISPLAY_NAME        = "Display Name A-Z"
SORT_ZA_DISPLAY_NAME        = "Display Name Z-A"

SORT_SECTION_CREATOR    = "Creator"
SORT_AZ_CREATOR         = "Creator A-Z"
SORT_ZA_CREATOR         = "Creator Z-A"

SORT_SECTION_CATEGORY   = "Category"
SORT_AZ_CATEGORY        = "Category A-Z"
SORT_ZA_CATEGORY        = "Category Z-A"

SORT_SECTION_STATUS         = "Status"
SORT_FAVORITES              = "Favorites (on top)"
SORT_UPDATES_AVAILABLE      = "Updates available (on top)"
SORT_MOD_HIDDEN             = "Mod Hidden (on top)"
SORT_MOD_REMOVED            = "Mod Removed (on top)"
SORT_ENABLED                = "Enabled (on top)"
SORT_DISABLED               = "Disabled (on top)"

SORT_SECTION_FILE_SIZE  = "File Size"
SORT_SMALLEST           = "Smallest first"
SORT_LARGEST            = "Largest first"

SORT_SECTION_INSTALL_DATE   = "Install Date"
SORT_NEW_TO_OLD             = "New to Old (install time)"
SORT_OLD_TO_NEW             = "Old to New (install time)"

# === Delete Mods Dialog ===
DLG_DELETE_TITLE            = "Delete ({count}) mods?"
BTN_YES_DELETE              = "Yes, Delete"
BTN_CANCEL                  = "Cancel"
MSG_NO_MODS_SELECTED_DELETE = "No mod files selected for deletion."
MSG_ENABLED_MODS_SKIPPED    = "Enabled mods were skipped because 'Protect enabled mods from deletion' is enabled."
MSG_MODS_DIR_NOT_FOUND      = "Mods directory not found. Please set a valid root folder."

# === Per-Mod Delete ===
DLG_DELETE_MOD_TITLE        = "Delete Mod"
MSG_CONFIRM_DELETE_MOD      = "Delete this mod?\n{filename}"

# === Disable Mods ===
MSG_NO_MODS_SELECTED_DISABLE    = "No mod files selected to disable."
DLG_DISABLE_TITLE               = "Disable Mods"
MSG_CONFIRM_DISABLE             = "Are you sure you want to disable the selected mods?"
MSG_DISABLED_WITH_ERRORS        = "Disabled {moved} mod(s), but {errors} error(s) occurred."
MSG_DISABLED_OK                 = "Disabled {moved} mod file(s)."

# === Restore Disabled Mods Dialog ===
MSG_NO_DISABLED_FOLDER          = "No disabled mods folder found."
MSG_NO_MODS_TO_RESTORE          = "No mods to restore in the disabled folder."
DLG_RESTORE_TITLE               = "Restore Disabled Mods"
LBL_RESTORE_CONFIRM             = "Restore these mods?"
BTN_SELECT_ALL                  = "Select All"
BTN_DESELECT_ALL                = "Deselect All"
BTN_RESTORE_SELECTED            = "Restore Selected"
MSG_RESTORED_WITH_ERRORS        = "Restored {restored} mod(s), but {errors} error(s) occurred."
MSG_RESTORED_OK                 = "Restored {restored} mod file(s)."

# === Toggle/Log Messages ===
LOG_TYPE_DISABLED               = "[{mod_type}] Disabled {count} mod(s)"
LOG_TYPE_ENABLED                = "[{mod_type}] Enabled {count} mod(s)"
LOG_MOD_LIST_ITEM               = "  - {mod_name}"
LOG_DISABLE_TOTAL               = "[DISABLE] Disabled {count} mod(s) successfully."
LOG_DISABLE_FAILED_ITEM         = "[{mod_type}] Failed to disable mod {mod_name}: {error}"
LOG_ENABLE_FAILED_ITEM          = "[{mod_type}] Failed to enable mod {mod_name}: {error}"

# === Mod Links ===
MSG_NO_MOD_LINKS        = "No mod links found to open."
MSG_CONFIRM_OPEN_LINKS  = "Open links for {count} selected mod(s)?"
MSG_OPEN_LINKS_INFO     = "This will open {count} browser tab(s)."

# === Mod Info Popup ===
TIP_REFRESH_NEXUS       = "Refresh Nexus info and redownload image"
TIP_DOWNLOAD_NEXUS      = "Download latest file from Nexus"
TIP_DOWNLOAD_MOD        = "Download Mod"
TIP_DELETE_MOD          = "Delete Mod"
LBL_NEXUS_DESCRIPTION   = "Description"
LBL_NEXUS_METADATA      = "Mod Stats"
LBL_NEXUS_DOWNLOADS     = "Downloads"
LBL_NEXUS_UNIQUE_DOWNLOADS = "Unique Downloads"
LBL_NEXUS_ENDORSEMENTS  = "Endorsements"
LBL_NEXUS_UPLOAD_DATE   = "Upload Date"
LBL_NEXUS_UPDATED_DATE  = "Last Updated"
LBL_NEXUS_CATEGORY      = "Category"
LBL_NEXUS_TAGS          = "Tags"
TIP_NEXUS_DOWNLOADS     = "Total downloads"
TIP_NEXUS_UNIQUE_DOWNLOADS = "Unique downloads"
TIP_NEXUS_ENDORSEMENTS  = "Endorsement count"
TIP_NEXUS_UPLOAD_DATE   = "Date the mod was first uploaded"
TIP_NEXUS_UPDATED_DATE  = "Date the mod was last updated"
BTN_CHECK_FOR_UPDATE    = "Check for Update"
DLG_TITLE_EDIT_MOD_ENTRY = "Edit Mod Entry"
LBL_EDIT_NAME           = "Name:"
LBL_EDIT_CREATOR        = "Creator:"
LBL_EDIT_CATEGORY       = "Category:"
LBL_EDIT_FILE           = "File:"
LBL_EDIT_SIZE           = "Size:"
LBL_EDIT_VERSION        = "Version:"
LBL_EDIT_LOCAL_VERSION  = "Local Version:"
LBL_EDIT_LATEST_VERSION = "Latest Version:"
LBL_EDIT_INSTALL_DATE   = "Install Date:"
LBL_EDIT_STATUS         = "Status:"
LBL_EDIT_DISPLAY_NAME   = "Display Name"
LBL_EDIT_NEXUS_ID_URL   = "Nexus Mod ID or URL"
BTN_SAVE                = "Save"
FMT_LOCAL_LATEST        = "Local: {local_version} | Latest: {latest_version}"
LBL_STATUS_ENABLED      = "Enabled"
LBL_STATUS_DISABLED     = "Disabled"
LBL_NO_IMAGE            = "No image"
LBL_ROW_CATEGORY        = "Category"
LBL_ROW_SIZE            = "Size"
LBL_ROW_FILE            = "File"
LBL_ROW_LOCAL           = "Local"
LBL_ROW_LATEST          = "Latest"
LBL_ROW_INSTALL         = "Install"
LBL_ROW_MOD_ID          = "Mod ID"
TAG_VALID_UP_TO_DATE    = "Valid & Up to Date"
TAG_UPDATE_REMOVED      = "Removed"
TAG_UPDATE_HIDDEN       = "Hidden"
TAG_UPDATE_AVAILABLE    = "Update Available"
TAG_REMOVED_DELETED     = "Removed/Deleted"

# === Force Update Options Dialog ===
DLG_FORCE_UPDATE_TITLE      = "Force Update Options"
LBL_FORCE_UPDATE_PROMPT     = "Which attributes do you want to force update?"
CB_DISPLAY_NAME             = "Display Name"
CB_THUMBNAIL                = "Thumbnail / Image"
CB_INSTALL_DATE             = "Install Date"
CB_LOCAL_VERSION            = "Local Version (for data2.pak, data3.pak etc style mods)"
BTN_APPLY                   = "Apply"

# ===== Sort/Filter: persistent filter =====
SORT_REMEMBER_CHOICE = "Persistent Filter"
TIP_SORT_REMEMBER_CHOICE = "Keep your last sort/filter choice, even after closing the app."
