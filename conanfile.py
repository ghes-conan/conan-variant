from conans import ConanFile, CMake

class ZenConan(ConanFile):
    name = 'variant'
    version = "1.4.0"
    url = "https://github.com/mpark/variant"
    settings = "os", "compiler", "build_type", "arch"
    generators = ("cmake", "cmake_paths")
    license = "vatic"
    description = "Fast variant"

    def source(self):
        self.run("wget --no-check-certificate https://github.com/mpark/variant/archive/v1.4.0.zip")
        self.run("unzip v1.4.0.zip")
        # self.run("cd variant && ")

    # https://docs.conan.io/en/latest/howtos/cmake_install.html#reuse-cmake-install
    def _configure_cmake(self):
        cmake = CMake(self)
        cmake.configure(source_folder="variant-1.4.0")
        return cmake

    def build(self):
        cmake = self._configure_cmake()
        cmake.build()

    def package(self):
        cmake = self._configure_cmake()
        cmake.install()

    def package_id(self):
        self.info.header_only()

    def package_info(self):
        pass
