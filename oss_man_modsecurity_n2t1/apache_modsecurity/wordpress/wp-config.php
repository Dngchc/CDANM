<?php
define( 'WP_CACHE', true );

/**
 * The base configuration for WordPress
 *
 * The wp-config.php creation script uses this file during the installation.
 * You don't have to use the website, you can copy this file to "wp-config.php"
 * and fill in the values.
 *
 * This file contains the following configurations:
 *
 * * Database settings
 * * Secret keys
 * * Database table prefix
 * * ABSPATH
 *
 * @link https://developer.wordpress.org/advanced-administration/wordpress/wp-config/
 *
 * @package WordPress
 */

// ** Database settings - You can get this info from your web host ** //
/** The name of the database for WordPress */
define( 'DB_NAME', 'wordpress' );

/** Database username */
define( 'DB_USER', 'wordpressuser' );

/** Database password */
define( 'DB_PASSWORD', 'password' );

/** Database hostname */
define( 'DB_HOST', 'localhost' );

/** Database charset to use in creating database tables. */
define( 'DB_CHARSET', 'utf8mb4' );

/** The database collate type. Don't change this if in doubt. */
define( 'DB_COLLATE', '' );

/**#@+
 * Authentication unique keys and salts.
 *
 * Change these to different unique phrases! You can generate these using
 * the {@link https://api.wordpress.org/secret-key/1.1/salt/ WordPress.org secret-key service}.
 *
 * You can change these at any point in time to invalidate all existing cookies.
 * This will force all users to have to log in again.
 *
 * @since 2.6.0
 */
define( 'AUTH_KEY',         'VGZ=MF?V}gg+VijHo?kmw%Z[jQdMu`z4~Oz;!}1L=.O%eZq>{.(nzAoW0m@j+2YJ' );
define( 'SECURE_AUTH_KEY',  ',~ILab5*g=b-d<WQdkw 1t%.[f]UEL>F[IL n?BGh7an_Y{:%t~!J5)Z)zQS<U^q' );
define( 'LOGGED_IN_KEY',    'y^A*Z(MVZ!jrnz)2CS=D3[TaB=fk{t-FqWMU@T5=BcOv+(=a|4RJP%]:yof!d,^)' );
define( 'NONCE_KEY',        'M^WyMg/EF`jY<g_;N!0}AVZ5jQF71toVqCo;oCHQZ[kj2)X~?KyX6).4.I]{^CK)' );
define( 'AUTH_SALT',        'e<.3X|n4+78D:xI0mGAj`ul5]vm )A1E8)^w8ohKu<Q(9QVZ_VEggd5Yow70_[WM' );
define( 'SECURE_AUTH_SALT', 'vBOCG$}E6E2qZbvweA^xPWp*s<c7%MJz4.C<&!#uWaQO/bZ^hwHM 5y!*_,.==S8' );
define( 'LOGGED_IN_SALT',   'iJ82T,w,o]/c]S^I InAgW;A%&wkO2Rk2nIi?j3 tJTY752P9=otFJ,QT}qr1A]v' );
define( 'NONCE_SALT',       'lIEUzYI5bk*&oQUxZAXR[*X+#y970U0]sKeF#z1/1Lk{?7-+4R]7CFBD#5HY[?Qm' );

/**#@-*/

/**
 * WordPress database table prefix.
 *
 * You can have multiple installations in one database if you give each
 * a unique prefix. Only numbers, letters, and underscores please!
 */
$table_prefix = 'wp_';

/**
 * For developers: WordPress debugging mode.
 *
 * Change this to true to enable the display of notices during development.
 * It is strongly recommended that plugin and theme developers use WP_DEBUG
 * in their development environments.
 *
 * For information on other constants that can be used for debugging,
 * visit the documentation.
 *
 * @link https://developer.wordpress.org/advanced-administration/debug/debug-wordpress/
 */
define( 'WP_DEBUG', false );

/* Add any custom values between this line and the "stop editing" line. */



/* That's all, stop editing! Happy publishing. */

/** Absolute path to the WordPress directory. */
if ( ! defined( 'ABSPATH' ) ) {
	define( 'ABSPATH', __DIR__ . '/' );
}

/** Sets up WordPress vars and included files. */
require_once ABSPATH . 'wp-settings.php';

