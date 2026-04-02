include "map_builder.lua"
include "trajectory_builder.lua"

options = {
  map_builder = MAP_BUILDER,
  trajectory_builder = TRAJECTORY_BUILDER,
  
  -- ============================================
  -- FRAME CONFIGURATION (Standard Nav2 Setup)
  -- ============================================
  -- Creates TF chain: map → odom → base_footprint → base_link
  
  map_frame = "map",
  tracking_frame = "base_footprint",    -- Track the base_footprint frame
  published_frame = "odom",             -- ← CHANGED: Cartographer publishes map → odom
  odom_frame = "odom",
  provide_odom_frame = true,            -- ← CHANGED: Cartographer provides map → odom transform
  publish_frame_projected_to_2d = true,
  
  -- ============================================
  -- SENSOR CONFIGURATION
  -- ============================================
  use_odometry = true,                  -- ← CHANGED: Use wheel odometry for better estimates
  use_nav_sat = false,
  use_landmarks = false,
  num_laser_scans = 1,
  num_multi_echo_laser_scans = 0,
  num_subdivisions_per_laser_scan = 1,
  num_point_clouds = 0,
  
  -- ============================================
  -- TIMING PARAMETERS
  -- ============================================
  lookup_transform_timeout_sec = 0.2,
  submap_publish_period_sec = 0.3,
  pose_publish_period_sec = 5e-3,
  trajectory_publish_period_sec = 30e-3,
  
  -- ============================================
  -- SAMPLING RATIOS
  -- ============================================
  rangefinder_sampling_ratio = 1.,
  odometry_sampling_ratio = 1.,
  fixed_frame_pose_sampling_ratio = 1.,
  imu_sampling_ratio = 1.,
  landmarks_sampling_ratio = 1.,
}

-- ============================================
-- MAP BUILDER CONFIGURATION
-- ============================================
MAP_BUILDER.use_trajectory_builder_2d = true

-- ============================================
-- 2D TRAJECTORY BUILDER CONFIGURATION
-- ============================================

-- LiDAR Range Settings
TRAJECTORY_BUILDER_2D.min_range = 0.12
TRAJECTORY_BUILDER_2D.max_range = 12.0
TRAJECTORY_BUILDER_2D.missing_data_ray_length = 3.0

-- Sensor Usage
TRAJECTORY_BUILDER_2D.use_imu_data = false

-- Scan Matching
TRAJECTORY_BUILDER_2D.use_online_correlative_scan_matching = true

-- Motion Filter (when to accept new scans)
TRAJECTORY_BUILDER_2D.motion_filter.max_time_seconds = 5.0
TRAJECTORY_BUILDER_2D.motion_filter.max_distance_meters = 0.01
TRAJECTORY_BUILDER_2D.motion_filter.max_angle_radians = math.rad(0.5)

-- Real-time Correlative Scan Matcher
TRAJECTORY_BUILDER_2D.real_time_correlative_scan_matcher.linear_search_window = 0.15
TRAJECTORY_BUILDER_2D.real_time_correlative_scan_matcher.angular_search_window = math.rad(20.)
TRAJECTORY_BUILDER_2D.real_time_correlative_scan_matcher.translation_delta_cost_weight = 10.
TRAJECTORY_BUILDER_2D.real_time_correlative_scan_matcher.rotation_delta_cost_weight = 1e-1

-- Ceres Scan Matcher
TRAJECTORY_BUILDER_2D.ceres_scan_matcher.occupied_space_weight = 1.
TRAJECTORY_BUILDER_2D.ceres_scan_matcher.translation_weight = 10.
TRAJECTORY_BUILDER_2D.ceres_scan_matcher.rotation_weight = 40.

-- ============================================
-- POSE GRAPH OPTIMIZATION CONFIGURATION
-- ============================================

-- Optimization frequency
POSE_GRAPH.optimize_every_n_nodes = 90

-- Loop Closure Settings
POSE_GRAPH.constraint_builder.min_score = 0.55
POSE_GRAPH.constraint_builder.global_localization_min_score = 0.6

-- Optimization weights for odometry
POSE_GRAPH.optimization_problem.odometry_translation_weight = 1e5
POSE_GRAPH.optimization_problem.odometry_rotation_weight = 1e5

return options