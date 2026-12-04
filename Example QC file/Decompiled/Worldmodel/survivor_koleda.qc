// Created by Crowbar 0.74

//$modelname "!survivors/survivor_Koleda.mdl"
$modelname "survivors/survivor_teenangst.mdl"

$scale 1.05
$Root "ValveBiped.Bip01_Pelvis"
$BodyGroup "body" {
	studio "Koleda_reference_body.dmx"
}
$BodyGroup "outline" {
	studio "Koleda_reference_outline.dmx"
}
$NekoModel "Koleda" {
	
	studio "Koleda_reference.dmx"
	
	eyeball righteye "ValveBiped.Bip01_Head1" -1.36981 -3.08 61.067 "eye_r" 1 4 "iris_unused" 1
	eyeball lefteye "ValveBiped.Bip01_Head1" 1.36981 -3.08 61.067 "eye_l" 1 -4 "iris_unused" 1

	mouth 0 "mouth" "ValveBiped.Bip01_Head1" 0 1 0
	
	$include "QCIs/bodyrules.qci"
	
	flexpair browsad
	flexpair browup
	flexpair browangry
	flexpair mouthA
	flexpair mouthE
	flexpair mouthO
	flexpair mouthsmile
	flexpair mouthsad
	flex mouthsurprised
	flex mouthbite
	flexpair eyeblink
	
	$include "QCIs/facerules.qci"
}
$ProceduralBones "survivor_koleda.vrd"
$scale 1.0
$Animation a_reference "Koleda_reference.dmx" {
	forceboneposrot "ValveBiped.Bip01_Pelvis" pos -1.442119 0 35.350025
	forceboneposrot "ValveBiped.Bip01_L_Thigh" pos 3.455587 0 0
	forceboneposrot "ValveBiped.Bip01_L_Calf" pos 16.572346 0 0
	forceboneposrot "ValveBiped.Bip01_L_Foot" pos 16.265829 0 0
	forceboneposrot "ValveBiped.Bip01_L_Toe0" pos 5.046457 0 0
	forceboneposrot "ValveBiped.Bip01_R_Thigh" pos -3.455587 0 0
	forceboneposrot "ValveBiped.Bip01_R_Calf" pos 16.572346 0 0
	forceboneposrot "ValveBiped.Bip01_R_Foot" pos 16.265831 0 0
	forceboneposrot "ValveBiped.Bip01_R_Toe0" pos 5.046457 0 0
	forceboneposrot "ValveBiped.Bip01_Spine" pos 0 3.703728 0.293189
	forceboneposrot "ValveBiped.Bip01_Spine1" pos 3.307846 0 0
	forceboneposrot "ValveBiped.Bip01_Spine2" pos 3.297962 0 0
	forceboneposrot "ValveBiped.Bip01_Spine4" pos 6.040985 0 0
	forceboneposrot "ValveBiped.Bip01_Neck1" pos 5.065758 0 0
	forceboneposrot "ValveBiped.Bip01_Head1" pos 3.993755 0 0
	forceboneposrot "ValveBiped.Bip01_L_Clavicle" pos 3.815876 1.385489 1.5
	forceboneposrot "ValveBiped.Bip01_L_UpperArm" pos 4.327093 0.000004 0
	forceboneposrot "ValveBiped.Bip01_L_Forearm" pos 11.105114 0 0
	forceboneposrot "ValveBiped.Bip01_L_Hand" pos 9.862099 -0.000011 -0.000031
	forceboneposrot "ValveBiped.Bip01_L_Finger4" pos 2.641094 0.214619 -1.073586
	forceboneposrot "ValveBiped.Bip01_L_Finger41" pos 1.361605 -0.000002 0
	forceboneposrot "ValveBiped.Bip01_L_Finger42" pos 0.779602 0.000002 0
	forceboneposrot "ValveBiped.Bip01_L_Finger3" pos 2.908712 0.221762 -0.431868
	forceboneposrot "ValveBiped.Bip01_L_Finger31" pos 1.597527 0.000001 0
	forceboneposrot "ValveBiped.Bip01_L_Finger32" pos 0.91268 0.000001 0
	forceboneposrot "ValveBiped.Bip01_L_Finger2" pos 3.26545 0.050007 0.415744
	forceboneposrot "ValveBiped.Bip01_L_Finger21" pos 1.86047 0 0
	forceboneposrot "ValveBiped.Bip01_L_Finger22" pos 1.061481 -0.000001 0
	forceboneposrot "ValveBiped.Bip01_L_Finger1" pos 3.340382 -0.242393 1.285012
	forceboneposrot "ValveBiped.Bip01_L_Finger11" pos 1.550753 0.000001 0
	forceboneposrot "ValveBiped.Bip01_L_Finger12" pos 0.904888 0.000001 0
	forceboneposrot "ValveBiped.Bip01_L_Finger0" pos 1.219385 -1.06386 0.837143
	forceboneposrot "ValveBiped.Bip01_L_Finger01" pos 1.496971 -0.000002 -0.000001
	forceboneposrot "ValveBiped.Bip01_L_Finger02" pos 1.100086 0 0
	forceboneposrot "ValveBiped.Bip01_R_Clavicle" pos 3.815876 1.385489 -1.5
	forceboneposrot "ValveBiped.Bip01_R_UpperArm" pos 4.327089 -0.000004 0
	forceboneposrot "ValveBiped.Bip01_R_Forearm" pos 11.105106 0 0.000004
	forceboneposrot "ValveBiped.Bip01_R_Hand" pos 9.86208 -0.000007 0.000017
	forceboneposrot "ValveBiped.Bip01_R_Finger4" pos 2.641111 0.211586 1.074188
	forceboneposrot "ValveBiped.Bip01_R_Finger41" pos 1.361601 0 0
	forceboneposrot "ValveBiped.Bip01_R_Finger42" pos 0.779604 0.000001 0
	forceboneposrot "ValveBiped.Bip01_R_Finger3" pos 2.90873 0.220541 0.432493
	forceboneposrot "ValveBiped.Bip01_R_Finger31" pos 1.597527 0 0
	forceboneposrot "ValveBiped.Bip01_R_Finger32" pos 0.912678 0 0
	forceboneposrot "ValveBiped.Bip01_R_Finger2" pos 3.265471 0.051184 -0.4156
	forceboneposrot "ValveBiped.Bip01_R_Finger21" pos 1.86047 0 0
	forceboneposrot "ValveBiped.Bip01_R_Finger22" pos 1.061485 0 0
	forceboneposrot "ValveBiped.Bip01_R_Finger1" pos 3.340403 -0.238762 -1.285691
	forceboneposrot "ValveBiped.Bip01_R_Finger11" pos 1.550755 0 0
	forceboneposrot "ValveBiped.Bip01_R_Finger12" pos 0.904886 0.000001 0
	forceboneposrot "ValveBiped.Bip01_R_Finger0" pos 1.21941 -1.061498 -0.840143
	forceboneposrot "ValveBiped.Bip01_R_Finger01" pos 1.496971 0.000002 0
	forceboneposrot "ValveBiped.Bip01_R_Finger02" pos 1.100088 0 0
	forceboneposrot "ValveBiped.weapon_bone" pos 2.2 0.636175 3.77378
	forceboneposrot "ValveBiped.L_weapon_bone" pos 2.856899 -1.536201 -0.9738
	forceboneposrot "ValveBiped.weapon_bolt_l" pos 0 -0.000002 0
}

$UnlockDefineBones
$DefineBone "ValveBiped.Bip01_Pelvis" "" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_L_Thigh" "ValveBiped.Bip01_Pelvis" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_L_Calf" "ValveBiped.Bip01_L_Thigh" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_L_Foot" "ValveBiped.Bip01_L_Calf" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_L_Toe0" "ValveBiped.Bip01_L_Foot" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_R_Thigh" "ValveBiped.Bip01_Pelvis" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_R_Calf" "ValveBiped.Bip01_R_Thigh" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_R_Foot" "ValveBiped.Bip01_R_Calf" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_R_Toe0" "ValveBiped.Bip01_R_Foot" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_Spine" "ValveBiped.Bip01_Pelvis" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_Spine1" "ValveBiped.Bip01_Spine" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_Spine2" "ValveBiped.Bip01_Spine1" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_Spine4" "ValveBiped.Bip01_Spine2" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_Neck1" "ValveBiped.Bip01_Spine4" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_Head1" "ValveBiped.Bip01_Neck1" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_L_Clavicle" "ValveBiped.Bip01_Spine4" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_L_UpperArm" "ValveBiped.Bip01_L_Clavicle" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_L_Forearm" "ValveBiped.Bip01_L_UpperArm" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_L_Hand" "ValveBiped.Bip01_L_Forearm" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_L_Finger4" "ValveBiped.Bip01_L_Hand" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_L_Finger41" "ValveBiped.Bip01_L_Finger4" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_L_Finger42" "ValveBiped.Bip01_L_Finger41" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_L_Finger3" "ValveBiped.Bip01_L_Hand" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_L_Finger31" "ValveBiped.Bip01_L_Finger3" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_L_Finger32" "ValveBiped.Bip01_L_Finger31" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_L_Finger2" "ValveBiped.Bip01_L_Hand" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_L_Finger21" "ValveBiped.Bip01_L_Finger2" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_L_Finger22" "ValveBiped.Bip01_L_Finger21" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_L_Finger1" "ValveBiped.Bip01_L_Hand" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_L_Finger11" "ValveBiped.Bip01_L_Finger1" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_L_Finger12" "ValveBiped.Bip01_L_Finger11" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_L_Finger0" "ValveBiped.Bip01_L_Hand" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_L_Finger01" "ValveBiped.Bip01_L_Finger0" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_L_Finger02" "ValveBiped.Bip01_L_Finger01" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_R_Clavicle" "ValveBiped.Bip01_Spine4" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_R_UpperArm" "ValveBiped.Bip01_R_Clavicle" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_R_Forearm" "ValveBiped.Bip01_R_UpperArm" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_R_Hand" "ValveBiped.Bip01_R_Forearm" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_R_Finger4" "ValveBiped.Bip01_R_Hand" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_R_Finger41" "ValveBiped.Bip01_R_Finger4" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_R_Finger42" "ValveBiped.Bip01_R_Finger41" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_R_Finger3" "ValveBiped.Bip01_R_Hand" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_R_Finger31" "ValveBiped.Bip01_R_Finger3" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_R_Finger32" "ValveBiped.Bip01_R_Finger31" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_R_Finger2" "ValveBiped.Bip01_R_Hand" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_R_Finger21" "ValveBiped.Bip01_R_Finger2" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_R_Finger22" "ValveBiped.Bip01_R_Finger21" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_R_Finger1" "ValveBiped.Bip01_R_Hand" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_R_Finger11" "ValveBiped.Bip01_R_Finger1" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_R_Finger12" "ValveBiped.Bip01_R_Finger11" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_R_Finger0" "ValveBiped.Bip01_R_Hand" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_R_Finger01" "ValveBiped.Bip01_R_Finger0" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_R_Finger02" "ValveBiped.Bip01_R_Finger01" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.attachment_bandage_armL" "ValveBiped.Bip01_L_Forearm" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.attachment_bandage_legL" "ValveBiped.Bip01_L_Thigh" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.attachment_bandage_legR" "ValveBiped.Bip01_R_Thigh" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.attachment_armL_T" "ValveBiped.Bip01_L_Forearm" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.attachment_armR_T" "ValveBiped.Bip01_R_Forearm" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.weapon_bone" "ValveBiped.Bip01_R_Hand" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.weapon_bone_Clip" "ValveBiped.weapon_bone" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.L_weapon_bone" "ValveBiped.Bip01_L_Hand" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.forward" "ValveBiped.Bip01_Head1" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.weapon_bone_extra" "ValveBiped.weapon_bone" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.weapon_bone_Clip2" "ValveBiped.Bip01_L_Hand" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.weapon_bone_Clip2_Bullets" "ValveBiped.weapon_bone_Clip2" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.weapon_bolt_l" "ValveBiped.Bip01_L_Hand" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.weapon_bone_Clip_Bullets" "ValveBiped.weapon_bone_Clip" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.weapon_bolt" "ValveBiped.weapon_bone" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.weapon_bolt_opposite" "ValveBiped.weapon_bone" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.weapon_charger" "ValveBiped.weapon_bone" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_L_Ulna" "ValveBiped.Bip01_L_Forearm" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_R_Ulna" "ValveBiped.Bip01_R_Forearm" 1 1 4 5 1 4 0 0 0 0 0 0

$CDMaterials ""
$CDMaterials "VoersieDEV\GirlsFrontline2Exilium\Koleda\SSR01\"

$PoseParameter "body_pitch" -90 90 loop 360
$PoseParameter "body_yaw" -90 90 loop 360
$PoseParameter "head_pitch" -90 90 loop 360
$PoseParameter "head_yaw" -90 90 loop 360

$IKChain "rhand" "ValveBiped.Bip01_R_Hand" knee 0.707 0.707 0
$IKChain "lhand" "ValveBiped.Bip01_L_Hand" knee 0.707 0.707 0
$IKChain "rfoot" "ValveBiped.Bip01_R_Foot" knee 0.707 -0.707 0
$IKChain "lfoot" "ValveBiped.Bip01_L_Foot" knee 0.707 -0.707 0
$IKChain "ikclip" "ValveBiped.weapon_bone_Clip" knee 0.707 -0.707 0

$IKAutoPlayLock "rfoot" 1 0.1
$IKAutoPlayLock "lfoot" 1 0.1

$include "../../../Files for L4D2/Survivors' Declaresequences/Zoey's anims/Zoey Mod.qci"

$Sequence proportions "Koleda_reference.dmx" subtract "a_reference" 0 autoplay delta 

$SurfaceProp "flesh"

$Contents "solid"

$IllumPosition 0 -0.861 33.401

$EyePosition 0 0 60

$MaxEyeDeflection 30

$ForcePhonemeCrossFade

$AmbientBoost

$MostlyOpaque

$Attachment "eyes" "ValveBiped.Bip01_Head1" 2.65 -1.23 0.00 rotate 0 -90 -90
$Attachment "mouth" "ValveBiped.Bip01_Head1" 0.8 -5.8 -0.15 rotate 0 -80 -90
$Attachment "legR" "ValveBiped.Bip01_R_Thigh" 0 0 0 rotate 0 0 0
$Attachment "legR_B" "ValveBiped.attachment_bandage_legR" 0 0 0 rotate -90 -90 0
$Attachment "molotov" "ValveBiped.Bip01_Pelvis" 6.25 3.04 -2.85 rotate 26.07 5.23 -89.64
$Attachment "pills" "ValveBiped.Bip01_Pelvis" -5.11 -0.49 3.22 rotate -0.71 177.48 91.57
$Attachment "grenade" "ValveBiped.Bip01_Pelvis" 5.55 4.03 2.44 rotate 0 0 -90
$attachment "pistol" "ValveBiped.Bip01_R_Thigh" -3.47 2.15 -5.69 rotate -3.66 -0.47 88.48
$Attachment "primary" "ValveBiped.Bip01_Spine4" 4.21 -2.88 -2.7 rotate -15.77 -173.22 167.93
$Attachment "medkit" "ValveBiped.Bip01_Spine4" -0.85 -5.42 -2.32 rotate 5.03 88.01 0
$Attachment "R_shoulderBladeAim" "ValveBiped.Bip01_Spine" 0 0 0 rotate 0 0 0
$Attachment "L_shoulderBladeAim" "ValveBiped.Bip01_Spine" 0 0 0 rotate 0 0 0
$Attachment "melee" "ValveBiped.Bip01_Spine4" 2.64 -4.1 4.45 rotate 24 175 97
$Attachment "lfoot" "ValveBiped.Bip01_L_Foot" 0 5 0 rotate 0 0 0
$Attachment "rfoot" "ValveBiped.Bip01_R_Foot" 0 5 0 rotate 0 0 0
$Attachment "muzzle_flash" "ValveBiped.Bip01_L_Hand" 0 0 0 rotate 0 0 0
$Attachment "survivor_neck" "ValveBiped.Bip01_Neck1" 0 0 0 rotate 0 0 0
$Attachment "forward" "ValveBiped.forward" 0 0 0 rotate 0 0 0
$Attachment "bleedout" "ValveBiped.Bip01_Pelvis" 9.5 10 5 rotate 0 0 0
$Attachment "survivor_light" "ValveBiped.Bip01_Spine2" 6 24 0 rotate 0 0 0
$Attachment "legL_B" "ValveBiped.attachment_bandage_legL" 0 0 0 rotate -90 -90 0
$Attachment "armL_B" "ValveBiped.attachment_bandage_armL" 0 0 0 rotate -90 -90 0
$Attachment "armL_T" "ValveBiped.attachment_armL_T" 0 0 0 rotate -90 -90 0
$Attachment "armR_T" "ValveBiped.attachment_armR_T" 0 0 0 rotate -90 -90 0
$Attachment "armL" "ValveBiped.Bip01_L_Forearm" 0 0 0 rotate 0 0 0
$Attachment "legL" "ValveBiped.Bip01_L_Calf" 0 0 0 rotate 0 0 0
$Attachment "thighL" "ValveBiped.Bip01_L_Thigh" 0 0 0 rotate 0 0 0
$Attachment "spine" "ValveBiped.Bip01_Spine" 0 0 0 rotate -90 -90 0

$CBox 0 0 0 0 0 0

$BBox -13 -13 0 13 13 72

$HBoxSet "L4D"
$HBox 3 "ValveBiped.Bip01_Pelvis" -6 -4.5 -4.5 6 4.5 4.5
$HBox 6 "ValveBiped.Bip01_L_Thigh" 5 -3.4 -2.85 19 2.6 2.15
$HBox 6 "ValveBiped.Bip01_L_Calf" 0.5 -1.5 -2 19.5 2.5 2
$HBox 6 "ValveBiped.Bip01_L_Toe0" -3.5 -0.5 -1.35 1.5 1.5 2.45
$HBox 7 "ValveBiped.Bip01_R_Thigh" 5 -3.4 -2.85 19 2.6 2.15
$HBox 7 "ValveBiped.Bip01_R_Calf" 0.5 -1.5 -2 19.5 2.5 2
$HBox 7 "ValveBiped.Bip01_R_Toe0" -3.5 -0.5 -1.35 1.5 1.5 2.45
$HBox 3 "ValveBiped.Bip01_Spine1" -5 -3 -5.5 5 5 5.5
$HBox 2 "ValveBiped.Bip01_Spine2" -2.5 -3.25 -5.75 11.5 5.25 5.75
$HBox 1 "ValveBiped.Bip01_Neck1" 0 -2 -2 4 2 2
$HBox 1 "ValveBiped.Bip01_Head1" -0.8 -3.8 -3.05 7.2 4.2 2.45
$HBox 4 "ValveBiped.Bip01_L_UpperArm" 0 -1.9 -1.8 11 1.7 1.8
$HBox 4 "ValveBiped.Bip01_L_Forearm" 0.5 -1.5 -1.5 11.5 1.5 1.5
$HBox 4 "ValveBiped.Bip01_L_Hand" 1.06 -1.29 -2.15 5.56 0.41 1.05
$HBox 5 "ValveBiped.Bip01_R_UpperArm" 0 -1.9 -1.8 11 1.7 1.8
$HBox 5 "ValveBiped.Bip01_R_Forearm" 0.5 -1.5 -1.5 11.5 1.5 1.5
$HBox 5 "ValveBiped.Bip01_R_Hand" 1.06 -1.29 -2.15 5.56 0.41 1.05
$SkipBoneInBBox

$BoneMerge "ValveBiped.Bip01_Pelvis"
$BoneMerge "ValveBiped.Bip01_Spine"
$BoneMerge "ValveBiped.Bip01_Spine1"
$BoneMerge "ValveBiped.Bip01_Spine2"
$BoneMerge "ValveBiped.Bip01_Spine4"
$BoneMerge "ValveBiped.Bip01_L_Clavicle"
$BoneMerge "ValveBiped.Bip01_L_UpperArm"
$BoneMerge "ValveBiped.Bip01_L_Forearm"
$BoneMerge "ValveBiped.Bip01_L_Hand"
$BoneMerge "ValveBiped.Bip01_L_Finger4"
$BoneMerge "ValveBiped.Bip01_L_Finger41"
$BoneMerge "ValveBiped.Bip01_L_Finger42"
$BoneMerge "ValveBiped.Bip01_L_Finger3"
$BoneMerge "ValveBiped.Bip01_L_Finger31"
$BoneMerge "ValveBiped.Bip01_L_Finger32"
$BoneMerge "ValveBiped.Bip01_L_Finger2"
$BoneMerge "ValveBiped.Bip01_L_Finger21"
$BoneMerge "ValveBiped.Bip01_L_Finger22"
$BoneMerge "ValveBiped.Bip01_L_Finger1"
$BoneMerge "ValveBiped.Bip01_L_Finger11"
$BoneMerge "ValveBiped.Bip01_L_Finger12"
$BoneMerge "ValveBiped.Bip01_L_Finger0"
$BoneMerge "ValveBiped.Bip01_L_Finger01"
$BoneMerge "ValveBiped.Bip01_L_Finger02"
$BoneMerge "ValveBiped.Bip01_R_Clavicle"
$BoneMerge "ValveBiped.Bip01_R_UpperArm"
$BoneMerge "ValveBiped.Bip01_R_Forearm"
$BoneMerge "ValveBiped.Bip01_R_Hand"
$BoneMerge "ValveBiped.Bip01_R_Finger4"
$BoneMerge "ValveBiped.Bip01_R_Finger41"
$BoneMerge "ValveBiped.Bip01_R_Finger42"
$BoneMerge "ValveBiped.Bip01_R_Finger3"
$BoneMerge "ValveBiped.Bip01_R_Finger31"
$BoneMerge "ValveBiped.Bip01_R_Finger32"
$BoneMerge "ValveBiped.Bip01_R_Finger2"
$BoneMerge "ValveBiped.Bip01_R_Finger21"
$BoneMerge "ValveBiped.Bip01_R_Finger22"
$BoneMerge "ValveBiped.Bip01_R_Finger1"
$BoneMerge "ValveBiped.Bip01_R_Finger11"
$BoneMerge "ValveBiped.Bip01_R_Finger12"
$BoneMerge "ValveBiped.Bip01_R_Finger0"
$BoneMerge "ValveBiped.Bip01_R_Finger01"
$BoneMerge "ValveBiped.Bip01_R_Finger02"
$BoneMerge "ValveBiped.weapon_bone"
$BoneMerge "ValveBiped.weapon_bone_Clip"
$BoneMerge "ValveBiped.L_weapon_bone"
$BoneMerge "ValveBiped.weapon_bone_extra"
$BoneMerge "ValveBiped.weapon_bone_Clip2"
$BoneMerge "ValveBiped.weapon_bone_Clip2_Bullets"
$BoneMerge "ValveBiped.weapon_bolt_l"
$BoneMerge "ValveBiped.weapon_bone_Clip_Bullets"
$BoneMerge "ValveBiped.weapon_bolt"
$BoneMerge "ValveBiped.weapon_bolt_opposite"
$BoneMerge "ValveBiped.weapon_charger"
$BoneMerge "ValveBiped.Bip01_L_Ulna"
$BoneMerge "ValveBiped.Bip01_R_Ulna"

$jigglebone "Hair_LB07"
{
	is_flexible
	{
		length 10
		tip_mass 10
		pitch_constraint -10 30
		pitch_stiffness 95
		pitch_damping 10
		yaw_stiffness 95
		yaw_damping 10
		yaw_constraint -30 30
		angle_constraint 39.999999
	}
}

$jigglebone "Hair_LB08"
{
	is_flexible
	{
		length 10
		tip_mass 10
		pitch_constraint -10 30
		pitch_stiffness 95
		pitch_damping 10
		yaw_stiffness 95
		yaw_damping 10
		yaw_constraint -30 30
		angle_constraint 39.999999
	}
}

$jigglebone "Hair_LB09"
{
	is_flexible
	{
		length 10
		tip_mass 10
		pitch_constraint -10 30
		pitch_stiffness 95
		pitch_damping 10
		yaw_stiffness 95
		yaw_damping 10
		yaw_constraint -30 30
		angle_constraint 39.999999
	}
}

$jigglebone "Hair_LB010"
{
	is_flexible
	{
		length 10
		tip_mass 10
		pitch_constraint -10 30
		pitch_stiffness 95
		pitch_damping 10
		yaw_stiffness 95
		yaw_damping 10
		yaw_constraint -30 30
		angle_constraint 39.999999
	}
}

$jigglebone "Hair_RB07"
{
	is_flexible
	{
		length 10
		tip_mass 10
		pitch_constraint -10 30
		pitch_stiffness 95
		pitch_damping 10
		yaw_stiffness 95
		yaw_damping 10
		yaw_constraint -30 30
		angle_constraint 39.999999
	}
}

$jigglebone "Hair_RB08"
{
	is_flexible
	{
		length 10
		tip_mass 10
		pitch_constraint -10 30
		pitch_stiffness 95
		pitch_damping 10
		yaw_stiffness 95
		yaw_damping 10
		yaw_constraint -30 30
		angle_constraint 39.999999
	}
}

$jigglebone "Hair_RB09"
{
	is_flexible
	{
		length 10
		tip_mass 10
		pitch_constraint -10 30
		pitch_stiffness 95
		pitch_damping 10
		yaw_stiffness 95
		yaw_damping 10
		yaw_constraint -30 30
		angle_constraint 39.999999
	}
}

$jigglebone "Hair_RB010"
{
	is_flexible
	{
		length 10
		tip_mass 10
		pitch_constraint -10 30
		pitch_stiffness 95
		pitch_damping 10
		yaw_stiffness 95
		yaw_damping 10
		yaw_constraint -30 30
		angle_constraint 39.999999
	}
}

$jigglebone "Cloth_L042"
{
	is_rigid
	{
		length 20
		tip_mass 400
		pitch_constraint 5 80
		pitch_friction 2
		pitch_bounce 0
		yaw_constraint -50 50
		yaw_friction 2
		yaw_bounce 0
	}
}

$jigglebone "Cloth_L044"
{
	is_flexible
	{
		length 6
		tip_mass 250
		pitch_stiffness 55
		pitch_damping 7
		yaw_stiffness 35
		yaw_damping 7
		along_stiffness 100
		along_damping 0
		angle_constraint 40
	}
}

$jigglebone "Cloth_L046"
{
	is_flexible
	{
		length 6
		tip_mass 250
		pitch_stiffness 54
		pitch_damping 7
		yaw_stiffness 40
		yaw_damping 7
		along_stiffness 100
		along_damping 0
		angle_constraint 50
	}
}

$jigglebone "Cloth_L048"
{
	is_rigid
	{
		length 20
		tip_mass 400
		pitch_constraint 5 80
		pitch_friction 2
		pitch_bounce 0
		yaw_constraint -50 50
		yaw_friction 2
		yaw_bounce 0
	}
}

$jigglebone "Cloth_L050"
{
	is_flexible
	{
		length 6
		tip_mass 250
		pitch_stiffness 55
		pitch_damping 7
		yaw_stiffness 35
		yaw_damping 7
		along_stiffness 100
		along_damping 0
		angle_constraint 40
	}
}

$jigglebone "Cloth_L052"
{
	is_flexible
	{
		length 6
		tip_mass 250
		pitch_stiffness 54
		pitch_damping 7
		yaw_stiffness 40
		yaw_damping 7
		along_stiffness 100
		along_damping 0
		angle_constraint 50
	}
}

$jigglebone "Cloth_R042"
{
	is_rigid
	{
		length 20
		tip_mass 400
		pitch_constraint 5 80
		pitch_friction 2
		pitch_bounce 0
		yaw_constraint -50 50
		yaw_friction 2
		yaw_bounce 0
	}
}

$jigglebone "Cloth_R044"
{
	is_flexible
	{
		length 6
		tip_mass 250
		pitch_stiffness 55
		pitch_damping 7
		yaw_stiffness 35
		yaw_damping 7
		along_stiffness 100
		along_damping 0
		angle_constraint 40
	}
}

$jigglebone "Cloth_R046"
{
	is_flexible
	{
		length 6
		tip_mass 250
		pitch_stiffness 54
		pitch_damping 7
		yaw_stiffness 40
		yaw_damping 7
		along_stiffness 100
		along_damping 0
		angle_constraint 50
	}
}

$jigglebone "Cloth_R048"
{
	is_rigid
	{
		length 20
		tip_mass 400
		pitch_constraint 5 80
		pitch_friction 2
		pitch_bounce 0
		yaw_constraint -50 50
		yaw_friction 2
		yaw_bounce 0
	}
}

$jigglebone "Cloth_R050"
{
	is_flexible
	{
		length 6
		tip_mass 250
		pitch_stiffness 55
		pitch_damping 7
		yaw_stiffness 35
		yaw_damping 7
		along_stiffness 100
		along_damping 0
		angle_constraint 40
	}
}

$jigglebone "Cloth_R052"
{
	is_flexible
	{
		length 6
		tip_mass 250
		pitch_stiffness 54
		pitch_damping 7
		yaw_stiffness 40
		yaw_damping 7
		along_stiffness 100
		along_damping 0
		angle_constraint 50
	}
}

$jigglebone "Cloth_R030"
{
	is_rigid
	{
		length 20
		tip_mass 400
		pitch_constraint -80 -5
		pitch_friction 2
		pitch_bounce 0
		yaw_constraint -50 50
		yaw_friction 2
		yaw_bounce 0
	}
}

$jigglebone "Cloth_R031"
{
	is_flexible
	{
		length 6
		tip_mass 250
		pitch_stiffness 55
		pitch_damping 7
		yaw_stiffness 35
		yaw_damping 7
		along_stiffness 100
		along_damping 0
		angle_constraint 40
	}
}

$jigglebone "Cloth_R033"
{
	is_flexible
	{
		length 6
		tip_mass 250
		pitch_stiffness 54
		pitch_damping 7
		yaw_stiffness 40
		yaw_damping 7
		along_stiffness 100
		along_damping 0
		angle_constraint 50
	}
}

$jigglebone "Cloth_R037"
{
	is_flexible
	{
		length 6
		tip_mass 250
		pitch_stiffness 55
		pitch_damping 7
		yaw_stiffness 35
		yaw_damping 7
		along_stiffness 100
		along_damping 0
		angle_constraint 40
	}
}

$jigglebone "Cloth_R039"
{
	is_flexible
	{
		length 6
		tip_mass 250
		pitch_stiffness 54
		pitch_damping 7
		yaw_stiffness 40
		yaw_damping 7
		along_stiffness 100
		along_damping 0
		angle_constraint 50
	}
}

$jigglebone "Cloth_L030"
{
	is_rigid
	{
		length 20
		tip_mass 400
		pitch_constraint -80 -5
		pitch_friction 2
		pitch_bounce 0
		yaw_constraint -50 50
		yaw_friction 2
		yaw_bounce 0
	}
}

$jigglebone "Cloth_L031"
{
	is_flexible
	{
		length 6
		tip_mass 250
		pitch_stiffness 55
		pitch_damping 7
		yaw_stiffness 35
		yaw_damping 7
		along_stiffness 100
		along_damping 0
		angle_constraint 40
	}
}

$jigglebone "Cloth_L033"
{
	is_flexible
	{
		length 6
		tip_mass 250
		pitch_stiffness 54
		pitch_damping 7
		yaw_stiffness 40
		yaw_damping 7
		along_stiffness 100
		along_damping 0
		angle_constraint 50
	}
}

$jigglebone "Cloth_L037"
{
	is_flexible
	{
		length 6
		tip_mass 250
		pitch_stiffness 55
		pitch_damping 7
		yaw_stiffness 35
		yaw_damping 7
		along_stiffness 100
		along_damping 0
		angle_constraint 40
	}
}

$jigglebone "Cloth_L039"
{
	is_flexible
	{
		length 6
		tip_mass 250
		pitch_stiffness 54
		pitch_damping 7
		yaw_stiffness 40
		yaw_damping 7
		along_stiffness 100
		along_damping 0
		angle_constraint 50
	}
}

$jigglebone "Hair_MF05"
{
	is_flexible
	{
		length 10
		tip_mass 10
		pitch_constraint -50 5
		pitch_stiffness 95
		pitch_damping 10
		yaw_stiffness 95
		yaw_damping 10
		yaw_constraint -20 20
		angle_constraint 69.999999
	}
}

$jigglebone "Hair_L06"
{
	is_flexible
	{
		length 10
		tip_mass 10
		pitch_constraint -50 5
		pitch_stiffness 95
		pitch_damping 10
		yaw_stiffness 95
		yaw_damping 10
		yaw_constraint -30 0
		angle_constraint 69.999999
	}
}

$jigglebone "Hair_L011"
{
	is_flexible
	{
		length 10
		tip_mass 10
		pitch_constraint -30 10
		pitch_stiffness 95
		pitch_damping 10
		yaw_stiffness 95
		yaw_damping 10
		yaw_constraint -30 0
		angle_constraint 49.999999
	}
}

$jigglebone "Hair_L013"
{
	is_flexible
	{
		length 10
		tip_mass 10
		pitch_constraint -50 10
		pitch_stiffness 95
		pitch_damping 10
		yaw_stiffness 95
		yaw_damping 10
		yaw_constraint -30 30
		angle_constraint 69.999999
	}
}

$jigglebone "Hair_L015"
{
	is_flexible
	{
		length 10
		tip_mass 10
		pitch_constraint -50 10
		pitch_stiffness 95
		pitch_damping 10
		yaw_stiffness 95
		yaw_damping 10
		yaw_constraint -30 30
		angle_constraint 69.999999
	}
}

$jigglebone "Hair_R06"
{
	is_flexible
	{
		length 10
		tip_mass 10
		pitch_constraint -50 5
		pitch_stiffness 95
		pitch_damping 10
		yaw_stiffness 95
		yaw_damping 10
		yaw_constraint 0 30
		angle_constraint 69.999999
	}
}

$jigglebone "Hair_R011"
{
	is_flexible
	{
		length 10
		tip_mass 10
		pitch_constraint -30 10
		pitch_stiffness 95
		pitch_damping 10
		yaw_stiffness 95
		yaw_damping 10
		yaw_constraint 0 30
		angle_constraint 49.999999
	}
}

$jigglebone "Hair_R013"
{
	is_flexible
	{
		length 10
		tip_mass 10
		pitch_constraint -50 10
		pitch_stiffness 95
		pitch_damping 10
		yaw_stiffness 95
		yaw_damping 10
		yaw_constraint -30 30
		angle_constraint 69.999999
	}
}

$jigglebone "Hair_R015"
{
	is_flexible
	{
		length 10
		tip_mass 10
		pitch_constraint -50 10
		pitch_stiffness 95
		pitch_damping 10
		yaw_stiffness 95
		yaw_damping 10
		yaw_constraint -30 30
		angle_constraint 69.999999
	}
}
